import unittest

from base_de_donnees.dto.etat_bien_dto import EtatBienDTO


class EtatBienDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        etatBienDTO = EtatBienDTO(id=1, nom="  Occupée  ")

        self.assertEqual(etatBienDTO.nom, "Occupée")
        self.assertEqual(
            etatBienDTO.to_dict(),
            {"id": 1, "nom": "Occupée"},
        )

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Occupée"},
            {"id": True, "nom": "Occupée"},
            {"id": 1, "nom": " "},
            {"id": 1, "nom": ""},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    EtatBienDTO(**fields)


if __name__ == "__main__":
    unittest.main()
