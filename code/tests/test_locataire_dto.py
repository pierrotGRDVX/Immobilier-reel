import unittest

from base_de_donnees.dto.locataire_dto import LocataireDTO


class LocataireDTOTest(unittest.TestCase):
    def test_normalizes_and_serializes(self):
        locataireDTO = LocataireDTO(
            id=1,
            nom="  Dupont  ",
            prenom="  Jean  ",
            dateNaissance="  2000-01-31  ",
            sexe="  M  ",
            telephone="  0612345678  ",
            email="  jean.dupont@example.com  ",
        )

        self.assertEqual(locataireDTO.nom, "Dupont")
        self.assertEqual(locataireDTO.prenom, "Jean")
        self.assertEqual(locataireDTO.dateNaissance, "2000-01-31")
        self.assertEqual(locataireDTO.sexe, "M")
        self.assertEqual(locataireDTO.telephone, "0612345678")
        self.assertEqual(locataireDTO.email, "jean.dupont@example.com")
        self.assertEqual(
            locataireDTO.to_dict(),
            {
                "id": 1,
                "nom": "Dupont",
                "prenom": "Jean",
                "dateNaissance": "2000-01-31",
                "sexe": "M",
                "telephone": "0612345678",
                "email": "jean.dupont@example.com",
            },
        )

    def test_from_dict(self):
        locataireDTO = LocataireDTO.from_dict(
            {
                "nom": "Dupont",
                "prenom": "Jean",
                "sexe": "M",
                "telephone": "0612345678",
                "email": "jean.dupont@example.com",
            }
        )

        self.assertIsNone(locataireDTO.id)
        self.assertIsNone(locataireDTO.dateNaissance)
        self.assertEqual(locataireDTO.nom, "Dupont")
        self.assertEqual(locataireDTO.prenom, "Jean")

    def test_from_dict_missing_field(self):
        with self.assertRaisesRegex(ValueError, "Champ obligatoire manquant"):
            LocataireDTO.from_dict({"nom": "Dupont"})

    def test_rejects_invalid_fields(self):
        invalidValues = (
            {"id": 0, "nom": "Dupont", "prenom": "Jean", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": True, "nom": "Dupont", "prenom": "Jean", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": 1, "nom": " ", "prenom": "Jean", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": 1, "nom": "Dupont", "prenom": "", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": 1, "nom": "Dupont", "prenom": "Jean", "sexe": " ", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": 1, "nom": "Dupont", "prenom": "Jean", "sexe": "M", "telephone": "", "email": "jean@example.com"},
            {"id": 1, "nom": "Dupont", "prenom": "Jean", "sexe": "M", "telephone": "0612345678", "email": " "},
            {"id": 1, "nom": "Dupont", "prenom": "Jean", "dateNaissance": "31/01/2000", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": 1, "nom": "Dupont", "prenom": "Jean", "dateNaissance": "2023-02-30", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
            {"id": 1, "nom": "Dupont", "prenom": "Jean", "dateNaissance": "2000-1-01", "sexe": "M", "telephone": "0612345678", "email": "jean@example.com"},
        )

        for fields in invalidValues:
            with self.subTest(fields=fields):
                with self.assertRaises(ValueError):
                    LocataireDTO(**fields)


if __name__ == "__main__":
    unittest.main()
