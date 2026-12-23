import unittest

from base_de_donnees.dto.property_dto import PropertyDTO


class PropertyDTOTest(unittest.TestCase):
    def setUp(self):
        self.propertyData = {
            "name": "Appartement centre-ville",
            "address": "10 rue de Paris, 75001 Paris",
            "priceEur": 250000,
            "surfaceM2": 75,
            "description": "Appartement lumineux",
        }

    def test_from_dict_normalizes_and_serializes(self):
        data = {
            **self.propertyData,
            "id": "property-id",
            "name": "  Appartement centre-ville  ",
            "description": "  Appartement lumineux  ",
        }

        propertyDTO = PropertyDTO.from_dict(data)

        self.assertEqual(propertyDTO.name, "Appartement centre-ville")
        self.assertEqual(propertyDTO.description, "Appartement lumineux")
        self.assertEqual(propertyDTO.to_dict()["priceEur"], 250000.0)
        self.assertEqual(propertyDTO.to_dict()["surfaceM2"], 75.0)
        self.assertEqual(propertyDTO.to_dict()["id"], "property-id")

    def test_locataire_id_is_serialized_and_validated(self):
        propertyDTO = PropertyDTO.from_dict({**self.propertyData, "locataireId": 3})

        self.assertEqual(propertyDTO.to_dict()["locataireId"], 3)

        for value in (0, -1, True, 1.5, "1"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "locataireId"):
                    PropertyDTO.from_dict({**self.propertyData, "locataireId": value})

    def test_missing_required_field_is_rejected(self):
        del self.propertyData["name"]

        with self.assertRaisesRegex(ValueError, "name"):
            PropertyDTO.from_dict(self.propertyData)

    def test_invalid_numbers_are_rejected(self):
        invalidValues = (
            ("priceEur", -1),
            ("priceEur", True),
            ("surfaceM2", 0),
            ("surfaceM2", float("inf")),
        )

        for fieldName, value in invalidValues:
            with self.subTest(fieldName=fieldName, value=value):
                data = {**self.propertyData, fieldName: value}
                with self.assertRaises(ValueError):
                    PropertyDTO.from_dict(data)

    def test_blank_address_is_rejected(self):
        data = {**self.propertyData, "address": "   "}

        with self.assertRaisesRegex(ValueError, "address"):
            PropertyDTO.from_dict(data)


if __name__ == "__main__":
    unittest.main()
