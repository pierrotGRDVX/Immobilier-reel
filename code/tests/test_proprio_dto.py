import unittest

from base_de_donnees.dto.proprio_dto import ProprioDTO


class ProprioDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        proprioDTO = ProprioDTO(id=1, nom="  Durand  ", prenom="  Alice  ")

        self.assertEqual(proprioDTO.nom, "Durand")
        self.assertEqual(proprioDTO.prenom, "Alice")
        self.assertEqual(
            proprioDTO.to_dict(),
            {"id": 1, "nom": "Durand", "prenom": "Alice"},
        )

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Durand", "prenom": "Alice"},
            {"id": True, "nom": "Durand", "prenom": "Alice"},
            {"id": 1, "nom": " ", "prenom": "Alice"},
            {"id": 1, "nom": "Durand", "prenom": ""},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    ProprioDTO(**fields)


if __name__ == "__main__":
    unittest.main()
