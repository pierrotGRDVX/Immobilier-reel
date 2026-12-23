import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.type_utilisation_dao import TypeUtilisationDAO


class TypeUtilisationDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.typeUtilisationDAO = TypeUtilisationDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_get_all_returns_initial_types_sorted_by_name(self):
        typesUtilisation = self.typeUtilisationDAO.getAll()

        self.assertEqual(
            [typeUtilisation.nom for typeUtilisation in typesUtilisation],
            [
                "Location meublée",
                "Location nue",
                "Logement principal",
                "Maison secondaire",
            ],
        )
        self.assertTrue(all(typeUtilisation.id > 0 for typeUtilisation in typesUtilisation))

    def test_initialization_does_not_duplicate_or_reseed_types(self):
        with self.typeUtilisationDAO.connect() as connection:
            connection.execute(
                "DELETE FROM typesUtilisation WHERE nom = ?",
                ("Location nue",),
            )

        TypeUtilisationDAO(self.cheminBase)
        typesUtilisation = self.typeUtilisationDAO.getAll()

        self.assertEqual(len(typesUtilisation), 3)
        self.assertNotIn(
            "Location nue",
            [typeUtilisation.nom for typeUtilisation in typesUtilisation],
        )


if __name__ == "__main__":
    unittest.main()
