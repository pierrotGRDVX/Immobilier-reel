import unittest

from base_de_donnees.dto.type_bien_dto import TypeBienDTO


class TypeBienDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        typeBienDTO = TypeBienDTO(id=1, nom="  Appartement  ")

        self.assertEqual(typeBienDTO.nom, "Appartement")
        self.assertEqual(typeBienDTO.to_dict(), {"id": 1, "nom": "Appartement"})

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Appartement"},
            {"id": True, "nom": "Appartement"},
            {"id": 1, "nom": " "},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    TypeBienDTO(**fields)


if __name__ == "__main__":
    unittest.main()
