import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.gestionnaire_bien_dao import GestionnaireBienDAO
from base_de_donnees.dto.gestionnaire_bien_dto import GestionnaireBienDTO


class GestionnaireBienDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.gestionnaireBienDAO = GestionnaireBienDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_create_gestionnaire_persists_all_fields(self):
        gestionnaireBienDTO = GestionnaireBienDTO(
            nom="Dupont",
            adresse="12 rue des Agences, 75001 Paris",
        )

        gestionnaireBienCree = self.gestionnaireBienDAO.create(gestionnaireBienDTO)

        self.assertIsNotNone(gestionnaireBienCree.id)
        with self.gestionnaireBienDAO.connect() as connection:
            ligne = connection.execute(
                "SELECT nom, adresse FROM gestionnaireBien"
            ).fetchone()
        self.assertEqual(
            tuple(ligne),
            ("Dupont", "12 rue des Agences, 75001 Paris"),
        )

    def test_get_all_returns_gestionnaires_sorted_by_name(self):
        with self.gestionnaireBienDAO.connect() as connection:
            connection.execute(
                "INSERT INTO gestionnaireBien (nom, adresse) VALUES (?, ?)",
                ("Martin", "5 rue de Paris, 75001 Paris"),
            )
            connection.execute(
                "INSERT INTO gestionnaireBien (nom, adresse) VALUES (?, ?)",
                ("Durand", "12 rue des Agences, 75001 Paris"),
            )

        gestionnairesBien = self.gestionnaireBienDAO.getAll()

        self.assertEqual(
            [gestionnaireBien.nom for gestionnaireBien in gestionnairesBien],
            ["Durand", "Martin"],
        )


if __name__ == "__main__":
    unittest.main()
