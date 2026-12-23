import tempfile
import unittest
from pathlib import Path

from routage.app import create_app


class AppTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.storageDir = Path(self.tempDir.name)
        self.app = create_app(self.storageDir)
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()
        self.propertyData = {
            "name": "Studio proche gare",
            "address": "5 place du Marché, 33000 Bordeaux",
            "priceEur": 125000,
            "surfaceM2": 28,
            "description": "Studio rénové",
        }

    def tearDown(self):
        self.tempDir.cleanup()

    def test_accueil_links_matching_javascript(self):
        for path in ("/", "/accueil.html"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"/static/js/accueil.js", response.data)
                self.assertIn(b"/static/css/accueil.css", response.data)
                self.assertIn(b"id=\"property-form\"", response.data)

        with self.client.get("/static/js/accueil.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"handleFormSubmit", scriptResponse.data)

    def test_ajout_bien_page_links_matching_javascript(self):
        response = self.client.get("/ajout_bien.html")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/static/js/ajout_bien.js", response.data)
        self.assertIn(b"/static/css/ajout_bien.css", response.data)
        self.assertIn(b"id=\"property-form\"", response.data)

        with self.client.get("/static/js/ajout_bien.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"handleFormSubmit", scriptResponse.data)

    def test_property_crud_api(self):
        emptyResponse = self.client.get("/api/properties")
        self.assertEqual(emptyResponse.status_code, 200)
        self.assertEqual(emptyResponse.get_json(), [])

        createResponse = self.client.post("/api/properties", json=self.propertyData)
        self.assertEqual(createResponse.status_code, 201)
        createdProperty = createResponse.get_json()
        propertyId = createdProperty["id"]

        listResponse = self.client.get("/api/properties")
        self.assertEqual(listResponse.get_json(), [createdProperty])

        getResponse = self.client.get(f"/api/properties/{propertyId}")
        self.assertEqual(getResponse.status_code, 200)
        self.assertEqual(getResponse.get_json(), createdProperty)

        updatedData = {**self.propertyData, "priceEur": 130000, "surfaceM2": 30}
        updateResponse = self.client.put(f"/api/properties/{propertyId}", json=updatedData)
        self.assertEqual(updateResponse.status_code, 200)
        self.assertEqual(updateResponse.get_json()["priceEur"], 130000.0)
        self.assertEqual(updateResponse.get_json()["id"], propertyId)

        deleteResponse = self.client.delete(f"/api/properties/{propertyId}")
        self.assertEqual(deleteResponse.status_code, 204)
        self.assertEqual(self.client.get(f"/api/properties/{propertyId}").status_code, 404)
        self.assertEqual(self.client.get("/api/properties").get_json(), [])

    def test_invalid_payload_returns_400(self):
        invalidData = {**self.propertyData, "priceEur": -10}

        response = self.client.post("/api/properties", json=invalidData)

        self.assertEqual(response.status_code, 400)
        self.assertIn("priceEur", response.get_json()["error"])

    def test_missing_payload_returns_400(self):
        response = self.client.post("/api/properties", json={})

        self.assertEqual(response.status_code, 400)
        self.assertIn("Champ obligatoire", response.get_json()["error"])

    def test_missing_property_returns_404(self):
        response = self.client.get(f"/api/properties/{'0' * 32}")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json(), {"error": "Bien introuvable."})

    def test_invalid_property_identifier_returns_400(self):
        response = self.client.get("/api/properties/invalid-id")

        self.assertEqual(response.status_code, 400)
        self.assertIn("Identifiant", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
