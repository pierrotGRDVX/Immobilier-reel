import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from base_de_donnees.dao.affectation_locataire_dao import AffectationLocataireDAO
from base_de_donnees.dao.locataire_dao import LocataireDAO
from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dto.locataire_dto import LocataireDTO
from base_de_donnees.dto.property_dto import PropertyDTO


class PropertyDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.storageDir = Path(self.tempDir.name)
        self.cheminBase = self.storageDir / "bdd_test.db"
        self.propertyDAO = PropertyDAO(self.cheminBase, self.storageDir)
        self.propertyData = {
            "name": "Maison avec jardin",
            "address": "25 avenue des Fleurs, 69000 Lyon",
            "priceEur": 320000,
            "surfaceM2": 110,
            "description": "Maison familiale",
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def create_property(self):
        return self.propertyDAO.create(PropertyDTO.from_dict(self.propertyData))

    def test_create_get_and_list(self):
        createdProperty = self.create_property()

        self.assertIsNotNone(createdProperty.id)
        with self.propertyDAO.connect() as connection:
            ligne = connection.execute(
                "SELECT name FROM biens WHERE id = ?",
                (createdProperty.id,),
            ).fetchone()
        self.assertEqual(ligne["name"], createdProperty.name)
        self.assertFalse(
            (self.storageDir / createdProperty.id / "property.json").exists()
        )
        self.assertEqual(self.propertyDAO.get_by_id(createdProperty.id), createdProperty)
        self.assertEqual(self.propertyDAO.get_all(), [createdProperty])

        reloadedDAO = PropertyDAO(self.cheminBase, self.storageDir)
        self.assertEqual(reloadedDAO.get_all(), [createdProperty])

    def test_update_preserves_identifier(self):
        createdProperty = self.create_property()
        updatedData = {**self.propertyData, "name": "Villa avec piscine", "surfaceM2": 140}

        updatedProperty = self.propertyDAO.update(
            createdProperty.id,
            PropertyDTO.from_dict(updatedData),
        )

        self.assertEqual(updatedProperty.id, createdProperty.id)
        self.assertEqual(updatedProperty.name, "Villa avec piscine")
        self.assertEqual(self.propertyDAO.get_by_id(createdProperty.id).surfaceM2, 140.0)
        self.assertEqual(len(self.propertyDAO.get_all()), 1)

    def test_delete_removes_property_row(self):
        createdProperty = self.create_property()

        self.propertyDAO.delete(createdProperty.id)

        with self.propertyDAO.connect() as connection:
            ligne = connection.execute(
                "SELECT 1 FROM biens WHERE id = ?",
                (createdProperty.id,),
            ).fetchone()
        self.assertIsNone(ligne)
        with self.assertRaises(KeyError):
            self.propertyDAO.get_by_id(createdProperty.id)

    def test_invalid_identifier_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Identifiant"):
            self.propertyDAO.get_by_id("../secret")

    def test_unknown_state_is_rejected(self):
        propertyDTO = PropertyDTO.from_dict({**self.propertyData, "etatBienId": 999})

        with self.assertRaisesRegex(ValueError, "état"):
            self.propertyDAO.create(propertyDTO)

    def test_legacy_json_is_imported_once_with_current_locataire(self):
        legacyDir = self.storageDir / "legacy"
        legacyDatabase = self.storageDir / "legacy.db"
        locataireDAO = LocataireDAO(legacyDatabase)
        locataire = locataireDAO.create(
            LocataireDTO(
                nom="Dupont",
                prenom="Jean",
                sexe="M",
                telephone="0612345678",
                email="jean.dupont@example.com",
            )
        )
        propertyId = "a" * 32
        propertyDir = legacyDir / propertyId
        propertyDir.mkdir(parents=True)
        propertyFile = propertyDir / "property.json"
        propertyFile.write_text(
            json.dumps(
                {
                    **self.propertyData,
                    "id": propertyId,
                    "locataireId": locataire.id,
                }
            ),
            encoding="utf-8",
        )

        legacyDAO = PropertyDAO(legacyDatabase, legacyDir)

        importedProperty = legacyDAO.get_by_id(propertyId)
        self.assertEqual(importedProperty.name, self.propertyData["name"])
        self.assertNotIn("locataireId", importedProperty.to_dict())
        affectation = AffectationLocataireDAO(legacyDatabase).get_current(propertyId)
        self.assertEqual(affectation.locataireId, locataire.id)
        self.assertEqual(affectation.dateDebut, date.today().isoformat())

        legacyDAO.delete(propertyId)
        reloadedDAO = PropertyDAO(legacyDatabase, legacyDir)

        self.assertEqual(reloadedDAO.get_all(), [])
        self.assertTrue(propertyFile.is_file())
        with reloadedDAO.connect() as connection:
            nombreAffectations = connection.execute(
                "SELECT COUNT(*) FROM affectationsLocataires WHERE bienId = ?",
                (propertyId,),
            ).fetchone()[0]
        self.assertEqual(nombreAffectations, 0)


if __name__ == "__main__":
    unittest.main()
