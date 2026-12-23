import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.type_bien_dao import TypeBienDAO


class TypeBienDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.typeBienDAO = TypeBienDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_get_all_returns_initial_types_sorted_by_name(self):
        typesBien = self.typeBienDAO.getAll()

        self.assertEqual(
            [typeBien.nom for typeBien in typesBien],
            ["Appartement", "Local commercial", "Maison", "Terrain"],
        )
        self.assertTrue(all(typeBien.id > 0 for typeBien in typesBien))

    def test_initialization_does_not_duplicate_or_reseed_types(self):
        with self.typeBienDAO.connect() as connection:
            connection.execute("DELETE FROM typesBien WHERE nom = ?", ("Maison",))

        TypeBienDAO(self.cheminBase)
        typesBien = self.typeBienDAO.getAll()

        self.assertEqual(len(typesBien), 3)
        self.assertNotIn("Maison", [typeBien.nom for typeBien in typesBien])


if __name__ == "__main__":
    unittest.main()
