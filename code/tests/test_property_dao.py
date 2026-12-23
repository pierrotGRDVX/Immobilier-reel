import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dto.property_dto import PropertyDTO


class PropertyDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.storageDir = Path(self.tempDir.name)
        self.propertyDAO = PropertyDAO(self.storageDir)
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
        propertyFile = self.storageDir / createdProperty.id / "property.json"
        self.assertTrue(propertyFile.is_file())
        self.assertEqual(self.propertyDAO.get_by_id(createdProperty.id), createdProperty)
        self.assertEqual(self.propertyDAO.get_all(), [createdProperty])

        reloadedDAO = PropertyDAO(self.storageDir)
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

    def test_delete_removes_property_file_and_directory(self):
        createdProperty = self.create_property()
        propertyDir = self.storageDir / createdProperty.id

        self.propertyDAO.delete(createdProperty.id)

        self.assertFalse(propertyDir.exists())
        with self.assertRaises(KeyError):
            self.propertyDAO.get_by_id(createdProperty.id)

    def test_invalid_identifier_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Identifiant"):
            self.propertyDAO.get_by_id("../secret")


if __name__ == "__main__":
    unittest.main()
