import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.assurance_dao import AssuranceDAO
from base_de_donnees.dao.proprio_dao import ProprioDAO
from base_de_donnees.dto.assurance_dto import AssuranceDTO


class AssuranceDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.proprioDAO = ProprioDAO(self.cheminBase)
        self.assuranceDAO = AssuranceDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def create_proprio(self):
        with self.proprioDAO.connect() as connection:
            curseur = connection.execute(
                "INSERT INTO proprio (nom, prenom) VALUES (?, ?)",
                ("Durand", "Alice"),
            )
        return curseur.lastrowid

    def test_create_assurance_persists_all_fields(self):
        personneId = self.create_proprio()
        assuranceDTO = AssuranceDTO(
            numeroAssure="ASS-001",
            numeroContrat="CT-2025-01",
            nomAgence="Agence Centre",
            adresseAgence="12 rue des Agences, 75001 Paris",
            personneId=personneId,
        )

        assuranceCreee = self.assuranceDAO.create(assuranceDTO)

        self.assertIsNotNone(assuranceCreee.id)
        with self.assuranceDAO.connect() as connection:
            ligne = connection.execute(
                """
                SELECT numeroAssure, numeroContrat, nomAgence, adresseAgence, personneId
                FROM assurancesProprietaireNonOccupant
                """
            ).fetchone()
        self.assertEqual(
            tuple(ligne),
            (
                "ASS-001",
                "CT-2025-01",
                "Agence Centre",
                "12 rue des Agences, 75001 Paris",
                personneId,
            ),
        )

    def test_unknown_proprio_is_rejected(self):
        assuranceDTO = AssuranceDTO(
            numeroAssure="ASS-001",
            numeroContrat="CT-2025-01",
            nomAgence="Agence Centre",
            adresseAgence="12 rue des Agences, 75001 Paris",
            personneId=999,
        )

        with self.assertRaisesRegex(ValueError, "propriétaire"):
            self.assuranceDAO.create(assuranceDTO)


if __name__ == "__main__":
    unittest.main()
