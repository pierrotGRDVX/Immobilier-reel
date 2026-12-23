import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.etat_bien_dao import EtatBienDAO


class EtatBienDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.etatBienDAO = EtatBienDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_get_all_returns_initial_etats_sorted_by_id(self):
        etatsBien = self.etatBienDAO.getAll()

        self.assertEqual(
            [etatBien.nom for etatBien in etatsBien],
            ["Occupée", "Non occupée", "En travaux", "En rénovation"],
        )
        self.assertTrue(all(etatBien.id > 0 for etatBien in etatsBien))

    def test_initialization_does_not_duplicate_or_reseed_etats(self):
        firstEtats = self.etatBienDAO.getAll()
        self.etatBienDAO.__init__(self.cheminBase)
        secondEtats = self.etatBienDAO.getAll()

        self.assertEqual(
            [(etat.id, etat.nom) for etat in firstEtats],
            [(etat.id, etat.nom) for etat in secondEtats],
        )


if __name__ == "__main__":
    unittest.main()
