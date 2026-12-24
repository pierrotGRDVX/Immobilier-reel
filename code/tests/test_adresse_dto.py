import unittest

from base_de_donnees.dto.adresse_dto import AdresseDTO
from base_de_donnees.dto.ville_dto import VilleDTO


class VilleDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        villeDTO = VilleDTO(id=1, nom="  Paris  ", codePostal="  75001  ")

        self.assertEqual(villeDTO.nom, "Paris")
        self.assertEqual(villeDTO.codePostal, "75001")
        self.assertEqual(
            villeDTO.to_dict(),
            {"id": 1, "nom": "Paris", "codePostal": "75001"},
        )

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Paris", "codePostal": "75001"},
            {"id": 1, "nom": " ", "codePostal": "75001"},
            {"id": 1, "nom": "Paris", "codePostal": ""},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    VilleDTO(**fields)


class AdresseDTOTest(unittest.TestCase):
    def setUp(self):
        self.adresseData = {
            "villeId": 1,
            "nomRue": "rue de Paris",
            "numeroRue": "10",
            "complement": "Appartement 4B",
        }

    def test_from_dict_normalizes_and_serializes(self):
        adresseDTO = AdresseDTO.from_dict(
            {
                **self.adresseData,
                "nomRue": "  rue de Paris  ",
                "numeroRue": "  10 bis  ",
                "complement": "  Appartement 4B  ",
            }
        )

        self.assertEqual(adresseDTO.nomRue, "rue de Paris")
        self.assertEqual(adresseDTO.numeroRue, "10 bis")
        self.assertEqual(adresseDTO.complement, "Appartement 4B")
        self.assertEqual(adresseDTO.to_dict()["villeId"], 1)
        self.assertIsNone(adresseDTO.to_dict()["id"])

    def test_complement_is_optional(self):
        del self.adresseData["complement"]

        adresseDTO = AdresseDTO.from_dict(self.adresseData)

        self.assertEqual(adresseDTO.complement, "")

        del self.adresseData["numeroRue"]
        adresseDTO = AdresseDTO.from_dict(self.adresseData)

        self.assertEqual(adresseDTO.numeroRue, "")

    def test_missing_required_field_is_rejected(self):
        del self.adresseData["nomRue"]

        with self.assertRaisesRegex(ValueError, "nomRue"):
            AdresseDTO.from_dict(self.adresseData)

    def test_invalid_fields_are_rejected(self):
        invalidValues = (
            ("villeId", 0),
            ("villeId", True),
            ("nomRue", " "),
            ("numeroRue", None),
            ("complement", None),
        )

        for fieldName, fieldValue in invalidValues:
            with self.subTest(fieldName=fieldName, fieldValue=fieldValue):
                with self.assertRaises(ValueError):
                    AdresseDTO.from_dict({**self.adresseData, fieldName: fieldValue})


if __name__ == "__main__":
    unittest.main()
