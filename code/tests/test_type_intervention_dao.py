import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.type_intervention_dao import TypeInterventionDAO


class TypeInterventionDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.typeInterventionDAO = TypeInterventionDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_get_all_returns_initial_types_sorted_by_name(self):
        typesIntervention = self.typeInterventionDAO.getAll()

        self.assertEqual(
            [typeIntervention.nom for typeIntervention in typesIntervention],
            [
                "Autres",
                "Chauffage",
                "Nettoyage",
                "Peinture",
                "Plomberie",
                "Serrurerie",
                "Électricité",
            ],
        )
        self.assertTrue(all(typeIntervention.id > 0 for typeIntervention in typesIntervention))

    def test_initialization_does_not_duplicate_or_reseed_types(self):
        with self.typeInterventionDAO.connect() as connection:
            connection.execute(
                "DELETE FROM typesIntervention WHERE nom = ?",
                ("Plomberie",),
            )

        TypeInterventionDAO(self.cheminBase)
        typesIntervention = self.typeInterventionDAO.getAll()

        self.assertEqual(len(typesIntervention), 6)
        self.assertNotIn(
            "Plomberie",
            [typeIntervention.nom for typeIntervention in typesIntervention],
        )


if __name__ == "__main__":
    unittest.main()
