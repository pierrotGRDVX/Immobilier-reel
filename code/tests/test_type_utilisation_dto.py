import unittest

from base_de_donnees.dto.type_utilisation_dto import TypeUtilisationDTO


class TypeUtilisationDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        typeUtilisationDTO = TypeUtilisationDTO(id=1, nom="  Location nue  ")

        self.assertEqual(typeUtilisationDTO.nom, "Location nue")
        self.assertEqual(
            typeUtilisationDTO.to_dict(),
            {"id": 1, "nom": "Location nue"},
        )

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Location nue"},
            {"id": True, "nom": "Location nue"},
            {"id": 1, "nom": " "},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    TypeUtilisationDTO(**fields)


if __name__ == "__main__":
    unittest.main()
