import unittest

from base_de_donnees.dto.type_intervention_dto import TypeInterventionDTO


class TypeInterventionDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        typeInterventionDTO = TypeInterventionDTO(id=1, nom="  Plomberie  ")

        self.assertEqual(typeInterventionDTO.nom, "Plomberie")
        self.assertEqual(
            typeInterventionDTO.to_dict(),
            {"id": 1, "nom": "Plomberie"},
        )

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Plomberie"},
            {"id": True, "nom": "Plomberie"},
            {"id": 1, "nom": " "},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    TypeInterventionDTO(**fields)


if __name__ == "__main__":
    unittest.main()
