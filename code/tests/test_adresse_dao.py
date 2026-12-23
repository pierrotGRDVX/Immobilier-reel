import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.adresse_dao import AdresseDAO
from base_de_donnees.dao.ville_dao import VilleDAO
from base_de_donnees.dto.adresse_dto import AdresseDTO


class AdresseDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.villeDAO = VilleDAO(self.cheminBase)
        self.adresseDAO = AdresseDAO(self.cheminBase)
        with self.villeDAO.connect() as connection:
            connection.execute(
                "INSERT INTO villes (nom, codePostal) VALUES (?, ?)",
                ("Lyon", "69000"),
            )
            connection.execute(
                "INSERT INTO villes (nom, codePostal) VALUES (?, ?)",
                ("Paris", "75001"),
            )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_get_all_cities(self):
        villes = self.villeDAO.getAll()

        self.assertEqual([ville.nom for ville in villes], ["Lyon", "Paris"])
        self.assertEqual(villes[1].codePostal, "75001")

    def test_create_address_persists_all_fields(self):
        adresseDTO = AdresseDTO(
            villeId=2,
            nomRue="rue de Paris",
            numeroRue="10",
            complement="Appartement 4B",
        )

        adresseCreee = self.adresseDAO.create(adresseDTO)

        self.assertIsNotNone(adresseCreee.id)
        with self.adresseDAO.connect() as connection:
            ligne = connection.execute(
                "SELECT villeId, nomRue, numeroRue, complement FROM adresses"
            ).fetchone()
        self.assertEqual(
            tuple(ligne),
            (2, "rue de Paris", "10", "Appartement 4B"),
        )

    def test_get_all_formatees_join_cities_and_formats_french_addresses(self):
        self.adresseDAO.create(
            AdresseDTO(
                villeId=2,
                nomRue="rue de Paris",
                numeroRue="10",
                complement="Appartement 4B",
            )
        )
        self.adresseDAO.create(
            AdresseDTO(
                villeId=1,
                nomRue="avenue des Fleurs",
                numeroRue="25",
            )
        )

        adresses = self.adresseDAO.getAllFormatees()

        self.assertEqual(
            [adresse.libelle for adresse in adresses],
            [
                "25 avenue des Fleurs, 69000 Lyon",
                "10 rue de Paris, Appartement 4B, 75001 Paris",
            ],
        )

    def test_unknown_city_is_rejected(self):
        adresseDTO = AdresseDTO(
            villeId=999,
            nomRue="rue de Paris",
            numeroRue="10",
        )

        with self.assertRaisesRegex(ValueError, "ville"):
            self.adresseDAO.create(adresseDTO)


if __name__ == "__main__":
    unittest.main()
