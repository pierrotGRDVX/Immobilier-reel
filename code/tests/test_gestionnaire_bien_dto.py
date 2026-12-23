import unittest

from base_de_donnees.dto.gestionnaire_bien_dto import GestionnaireBienDTO


class GestionnaireBienDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        gestionnaireBienDTO = GestionnaireBienDTO(
            id=1,
            nom="  Dupont  ",
            adresse="  12 rue des Agences, 75001 Paris  ",
        )

        self.assertEqual(gestionnaireBienDTO.nom, "Dupont")
        self.assertEqual(gestionnaireBienDTO.adresse, "12 rue des Agences, 75001 Paris")
        self.assertEqual(
            gestionnaireBienDTO.to_dict(),
            {
                "id": 1,
                "nom": "Dupont",
                "adresse": "12 rue des Agences, 75001 Paris",
            },
        )

    def test_from_dict(self):
        gestionnaireBienDTO = GestionnaireBienDTO.from_dict(
            {
                "nom": "Dupont",
                "adresse": "12 rue des Agences, 75001 Paris",
            }
        )

        self.assertIsNone(gestionnaireBienDTO.id)
        self.assertEqual(gestionnaireBienDTO.nom, "Dupont")
        self.assertEqual(gestionnaireBienDTO.adresse, "12 rue des Agences, 75001 Paris")

    def test_from_dict_missing_field(self):
        with self.assertRaisesRegex(ValueError, "Champ obligatoire manquant"):
            GestionnaireBienDTO.from_dict({"nom": "Dupont"})

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Dupont", "adresse": "12 rue des Agences"},
            {"id": True, "nom": "Dupont", "adresse": "12 rue des Agences"},
            {"id": 1, "nom": " ", "adresse": "12 rue des Agences"},
            {"id": 1, "nom": "Dupont", "adresse": ""},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    GestionnaireBienDTO(**fields)


if __name__ == "__main__":
    unittest.main()
