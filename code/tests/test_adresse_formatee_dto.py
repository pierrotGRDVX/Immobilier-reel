import unittest

from base_de_donnees.dto.adresse_formatee_dto import AdresseFormateeDTO


class AdresseFormateeDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        adresseDTO = AdresseFormateeDTO(
            id=1,
            libelle="  10 rue de Paris, 75001 Paris  ",
        )

        self.assertEqual(adresseDTO.libelle, "10 rue de Paris, 75001 Paris")
        self.assertEqual(
            adresseDTO.to_dict(),
            {"id": 1, "libelle": "10 rue de Paris, 75001 Paris"},
        )

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "libelle": "10 rue de Paris, 75001 Paris"},
            {"id": True, "libelle": "10 rue de Paris, 75001 Paris"},
            {"id": 1, "libelle": " "},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    AdresseFormateeDTO(**fields)


if __name__ == "__main__":
    unittest.main()
