import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.intervention_dao import InterventionDAO
from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dto.intervention_dto import InterventionDTO
from base_de_donnees.dto.property_dto import PropertyDTO


class InterventionDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.propertyDAO = PropertyDAO(self.cheminBase)
        self.interventionDAO = InterventionDAO(self.cheminBase)
        self.property = self.propertyDAO.create(
            PropertyDTO(
                name="Appartement test",
                address="1 rue du Test",
                priceEur=100000,
                surfaceM2=50,
            )
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def intervention(self, dateIntervention, typeIntervention="Plomberie"):
        return InterventionDTO(
            bienId=self.property.id,
            typeIntervention=typeIntervention,
            description="Remplacement du robinet",
            dateIntervention=dateIntervention,
            cout=120.5,
            statut="terminée",
            prestataire="Martin Plomberie",
        )

    def test_create_and_list_interventions_by_descending_date(self):
        older = self.interventionDAO.create(self.intervention("2026-01-01"))
        newer = self.interventionDAO.create(
            self.intervention("2026-02-01", "Électricité")
        )

        interventions = self.interventionDAO.get_all(self.property.id)

        self.assertEqual([item.id for item in interventions], [newer.id, older.id])
        self.assertEqual(interventions[1].prestataire, "Martin Plomberie")
        self.assertEqual(interventions[1].cout, 120.5)
        with self.interventionDAO.connect() as connection:
            ligne = connection.execute(
                "SELECT typeIntervention, statut FROM interventions WHERE id = ?",
                (older.id,),
            ).fetchone()
        self.assertEqual(tuple(ligne), ("Plomberie", "terminée"))

    def test_unknown_property_is_rejected(self):
        unknownId = "0" * 32
        interventionDTO = InterventionDTO(
            bienId=unknownId,
            typeIntervention="Plomberie",
            dateIntervention="2026-01-01",
        )

        with self.assertRaises(KeyError):
            self.interventionDAO.create(interventionDTO)
        with self.assertRaises(KeyError):
            self.interventionDAO.get_all(unknownId)

    def test_property_delete_cascades_interventions(self):
        self.interventionDAO.create(self.intervention("2026-01-01"))

        self.propertyDAO.delete(self.property.id)

        with self.interventionDAO.connect() as connection:
            count = connection.execute(
                "SELECT COUNT(*) FROM interventions WHERE bienId = ?",
                (self.property.id,),
            ).fetchone()[0]
        self.assertEqual(count, 0)


if __name__ == "__main__":
    unittest.main()
