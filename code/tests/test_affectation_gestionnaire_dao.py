import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.affectation_gestionnaire_dao import AffectationGestionnaireDAO
from base_de_donnees.dao.gestionnaire_bien_dao import GestionnaireBienDAO
from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dto.affectation_gestionnaire_dto import AffectationGestionnaireDTO
from base_de_donnees.dto.gestionnaire_bien_dto import GestionnaireBienDTO
from base_de_donnees.dto.property_dto import PropertyDTO


class AffectationGestionnaireDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.propertyDAO = PropertyDAO(self.cheminBase)
        self.gestionnaireDAO = GestionnaireBienDAO(self.cheminBase)
        self.affectationDAO = AffectationGestionnaireDAO(self.cheminBase)
        self.property = self.propertyDAO.create(
            PropertyDTO(
                name="Appartement test",
                address="1 rue du Test",
                priceEur=100000,
                surfaceM2=50,
            )
        )
        self.firstGestionnaire = self.create_gestionnaire("Agence Centre")
        self.secondGestionnaire = self.create_gestionnaire("Agence Nord")

    def tearDown(self):
        self.tempDir.cleanup()

    def create_gestionnaire(self, nom):
        return self.gestionnaireDAO.create(
            GestionnaireBienDTO(nom=nom, adresse="1 rue des Agences")
        )

    def affectation(self, gestionnaireId, dateDebut, numeroContrat="CT-001"):
        return AffectationGestionnaireDTO(
            bienId=self.property.id,
            gestionnaireId=gestionnaireId,
            dateDebut=dateDebut,
            numeroContrat=numeroContrat,
        )

    def test_change_preserves_contract_history(self):
        self.affectationDAO.assign(
            self.affectation(self.firstGestionnaire.id, "2026-01-01", "CT-001")
        )
        self.affectationDAO.assign(
            self.affectation(self.secondGestionnaire.id, "2026-02-01", "CT-002")
        )

        current = self.affectationDAO.get_current(self.property.id)
        history = self.affectationDAO.get_all(self.property.id)
        self.assertEqual(current.gestionnaireId, self.secondGestionnaire.id)
        self.assertEqual(current.numeroContrat, "CT-002")
        self.assertEqual(history[1].numeroContrat, "CT-001")
        self.assertEqual(history[1].dateFin, "2026-02-01")
        self.assertEqual(
            self.affectationDAO.get_current_ids(),
            {self.property.id: self.secondGestionnaire.id},
        )

    def test_unknown_gestionnaire_and_retroactive_change_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "gestionnaire"):
            self.affectationDAO.assign(self.affectation(999, "2026-01-01"))
        self.affectationDAO.assign(
            self.affectation(self.firstGestionnaire.id, "2026-01-01")
        )
        with self.assertRaisesRegex(ValueError, "postérieure"):
            self.affectationDAO.assign(
                self.affectation(self.secondGestionnaire.id, "2025-12-01")
            )

    def test_property_delete_cascades_gestionnaire_history(self):
        self.affectationDAO.assign(
            self.affectation(self.firstGestionnaire.id, "2026-01-01")
        )

        self.propertyDAO.delete(self.property.id)

        with self.affectationDAO.connect() as connection:
            count = connection.execute(
                "SELECT COUNT(*) FROM affectationsGestionnaires WHERE bienId = ?",
                (self.property.id,),
            ).fetchone()[0]
        self.assertEqual(count, 0)


if __name__ == "__main__":
    unittest.main()
