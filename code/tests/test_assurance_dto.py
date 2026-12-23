import unittest

from base_de_donnees.dto.assurance_dto import AssuranceDTO


class AssuranceDTOTest(unittest.TestCase):
    def setUp(self):
        self.assuranceData = {
            "numeroAssure": "ASS-001",
            "numeroContrat": "CT-2025-01",
            "nomAgence": "Agence Centre",
            "adresseAgence": "12 rue des Agences, 75001 Paris",
            "personneId": 1,
        }

    def test_from_dict_normalizes_and_serializes(self):
        assuranceDTO = AssuranceDTO.from_dict(
            {
                **self.assuranceData,
                "numeroAssure": "  ASS-001  ",
                "nomAgence": "  Agence Centre  ",
            }
        )

        self.assertEqual(assuranceDTO.numeroAssure, "ASS-001")
        self.assertEqual(assuranceDTO.nomAgence, "Agence Centre")
        self.assertEqual(assuranceDTO.to_dict()["personneId"], 1)
        self.assertIsNone(assuranceDTO.to_dict()["id"])

    def test_missing_required_field_is_rejected(self):
        del self.assuranceData["numeroContrat"]

        with self.assertRaisesRegex(ValueError, "numeroContrat"):
            AssuranceDTO.from_dict(self.assuranceData)

    def test_invalid_fields_are_rejected(self):
        invalidValues = (
            ("personneId", 0),
            ("personneId", True),
            ("numeroAssure", " "),
            ("nomAgence", ""),
            ("adresseAgence", None),
        )

        for fieldName, fieldValue in invalidValues:
            with self.subTest(fieldName=fieldName, fieldValue=fieldValue):
                with self.assertRaises(ValueError):
                    AssuranceDTO.from_dict(
                        {**self.assuranceData, fieldName: fieldValue}
                    )


if __name__ == "__main__":
    unittest.main()
