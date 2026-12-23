import unittest

from base_de_donnees.dto.affectation_gestionnaire_dto import AffectationGestionnaireDTO
from base_de_donnees.dto.affectation_locataire_dto import AffectationLocataireDTO
from base_de_donnees.dto.intervention_dto import InterventionDTO


class InterventionDTOTest(unittest.TestCase):
    def test_normalizes_fields_and_defaults(self):
        intervention = InterventionDTO.from_dict(
            {
                "typeIntervention": "  Plomberie  ",
                "dateIntervention": "2026-01-15",
                "description": "  Robinet  ",
                "cout": 100,
                "prestataire": "  Martin  ",
            }
        )

        self.assertEqual(intervention.typeIntervention, "Plomberie")
        self.assertEqual(intervention.description, "Robinet")
        self.assertEqual(intervention.prestataire, "Martin")
        self.assertEqual(intervention.cout, 100.0)
        self.assertEqual(intervention.statut, "prévue")

    def test_rejects_invalid_dates_costs_and_blank_fields(self):
        for value in ("2026-02-30", "20260101", "01/01/2026", 20260101):
            with self.subTest(dateIntervention=value):
                with self.assertRaisesRegex(ValueError, "dateIntervention"):
                    InterventionDTO(
                        typeIntervention="Plomberie",
                        dateIntervention=value,
                    )
        for value in (-1, float("inf"), True, "100"):
            with self.subTest(cout=value):
                with self.assertRaisesRegex(ValueError, "cout"):
                    InterventionDTO(
                        typeIntervention="Plomberie",
                        dateIntervention="2026-01-01",
                        cout=value,
                    )
        with self.assertRaisesRegex(ValueError, "typeIntervention"):
            InterventionDTO(typeIntervention=" ", dateIntervention="2026-01-01")


class AffectationLocataireDTOTest(unittest.TestCase):
    def test_validates_locataire_and_period(self):
        affectation = AffectationLocataireDTO(
            locataireId=1,
            dateDebut="2026-01-01",
            dateFin="2026-02-01",
        )
        self.assertEqual(affectation.dateFin, "2026-02-01")

        for locataireId in (0, -1, True, 1.5, "1"):
            with self.subTest(locataireId=locataireId):
                with self.assertRaisesRegex(ValueError, "locataireId"):
                    AffectationLocataireDTO(
                        locataireId=locataireId,
                        dateDebut="2026-01-01",
                    )
        for dateFin in ("2026-01-01", "2025-12-31"):
            with self.subTest(dateFin=dateFin):
                with self.assertRaisesRegex(ValueError, "dateFin"):
                    AffectationLocataireDTO(
                        locataireId=1,
                        dateDebut="2026-01-01",
                        dateFin=dateFin,
                    )


class AffectationGestionnaireDTOTest(unittest.TestCase):
    def test_normalizes_contract_and_validates_period(self):
        affectation = AffectationGestionnaireDTO(
            gestionnaireId=1,
            dateDebut="2026-01-01",
            numeroContrat="  CT-001  ",
        )
        self.assertEqual(affectation.numeroContrat, "CT-001")

        with self.assertRaisesRegex(ValueError, "gestionnaireId"):
            AffectationGestionnaireDTO(
                gestionnaireId=True,
                dateDebut="2026-01-01",
            )
        with self.assertRaisesRegex(ValueError, "dateFin"):
            AffectationGestionnaireDTO(
                gestionnaireId=1,
                dateDebut="2026-02-01",
                dateFin="2026-01-01",
            )


if __name__ == "__main__":
    unittest.main()
