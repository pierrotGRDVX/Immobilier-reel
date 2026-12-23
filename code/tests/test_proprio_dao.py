import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.proprio_dao import ProprioDAO


class ProprioDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.proprioDAO = ProprioDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_get_all_returns_proprios_sorted_by_name(self):
        with self.proprioDAO.connect() as connection:
            connection.execute(
                "INSERT INTO proprio (nom, prenom) VALUES (?, ?)",
                ("Martin", "Bob"),
            )
            connection.execute(
                "INSERT INTO proprio (nom, prenom) VALUES (?, ?)",
                ("Durand", "Alice"),
            )

        proprios = self.proprioDAO.getAll()

        self.assertEqual(
            [(proprio.nom, proprio.prenom) for proprio in proprios],
            [("Durand", "Alice"), ("Martin", "Bob")],
        )


if __name__ == "__main__":
    unittest.main()
