import re
import tempfile
import unittest
from pathlib import Path

from routage.app import create_app


class AppTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.storageDir = Path(self.tempDir.name)
        self.app = create_app(self.storageDir, self.storageDir / "bdd_test.db")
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

    def create_city(self, nom, codePostal):
        with self.app.extensions["ville_dao"].connect() as connection:
            curseur = connection.execute(
                "INSERT INTO villes (nom, codePostal) VALUES (?, ?)",
                (nom, codePostal),
            )
        return curseur.lastrowid

    def create_proprio(self, nom="Durand", prenom="Alice"):
        with self.app.extensions["proprio_dao"].connect() as connection:
            curseur = connection.execute(
                "INSERT INTO proprio (nom, prenom) VALUES (?, ?)",
                (nom, prenom),
            )
        return curseur.lastrowid

    def create_locataire(
        self,
        nom="Dupont",
        prenom="Jean",
        sexe="M",
        telephone="0612345678",
        email="jean.dupont@example.com",
        dateNaissance=None,
    ):
        with self.app.extensions["locataire_dao"].connect() as connection:
            curseur = connection.execute(
                """
                INSERT INTO locataire (
                    nom, prenom, dateNaissance, sexe, telephone, email
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (nom, prenom, dateNaissance, sexe, telephone, email),
            )
        return curseur.lastrowid

    def test_accueil_links_matching_javascript(self):
        for path in ("/", "/accueil.html"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"/static/js/Accueil.js", response.data)
                self.assertIn(b"/static/css/Accueil.css", response.data)
                page = response.get_data(as_text=True)
                self.assertIn('id="IPT_nom"', page)
                self.assertIn('id="IPT_adresse"', page)
                self.assertIn('id="IPT_prixEur"', page)
                self.assertIn('id="IPT_surfaceM2"', page)
                self.assertIn('id="TXT_description"', page)
                self.assertIn('for="IPT_nom"', page)
                self.assertIn('for="IPT_adresse"', page)
                self.assertIn('for="IPT_prixEur"', page)
                self.assertIn('for="IPT_surfaceM2"', page)
                self.assertIn('for="TXT_description"', page)
                self.assertIn(b"id=\"formulaire-bien\"", response.data)

        with self.client.get("/static/js/Accueil.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"handleFormSubmit", scriptResponse.data)
            self.assertIn(b"titre-box title is-5", scriptResponse.data)

        with self.client.get("/static/css/Accueil.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)

    def test_gestionbien_page_links_matching_javascript(self):
        response = self.client.get("/gestionbien.html")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/static/js/Gestion_Bien.js", response.data)
        self.assertIn(b"/static/css/Gestion_Bien.css", response.data)
        page = response.get_data(as_text=True)
        self.assertIn('data-url-info="/infobien.html"', page)
        self.assertIn('for="IPT_gestionnaire_nom"', page)
        self.assertIn('for="SLT_locataire_sexe"', page)
        self.assertIn(b"id=\"page-status\"", response.data)
        self.assertIn(b"Ajouter bien", response.data)
        self.assertIn(b"href=\"/ajouterbien.html\"", response.data)
        self.assertIn(b"href=\"/nouvelleintervention.html\"", response.data)
        self.assertIn("Nouvelle intervention".encode("utf-8"), response.data)
        self.assertIn(b"id=\"biens-table\"", response.data)
        self.assertIn(b"id=\"biens-table-body\"", response.data)
        self.assertIn(b"Adresse", response.data)
        self.assertIn(b"Occup\xc3\xa9", response.data)
        self.assertIn("État".encode("utf-8"), response.data)
        self.assertIn(b"id=\"ouvrir-gestionnaire-modal\"", response.data)
        self.assertIn("Ajouter gestionnaire de biens".encode("utf-8"), response.data)
        self.assertIn(b"id=\"ouvrir-locataire-modal\"", response.data)
        self.assertIn("Ajouter locataire".encode("utf-8"), response.data)
        self.assertIn(b"id=\"gestionnaire-modal\"", response.data)
        self.assertIn("Gestionnaire de biens".encode("utf-8"), response.data)
        self.assertIn(b"id=\"gestionnaire-form\"", response.data)
        self.assertIn(b"id=\"IPT_gestionnaire_nom\"", response.data)
        self.assertIn(b"id=\"IPT_gestionnaire_adresse\"", response.data)
        self.assertIn(b"id=\"locataire-modal\"", response.data)
        self.assertIn(b"id=\"locataire-form\"", response.data)
        self.assertIn(b"id=\"IPT_locataire_nom\"", response.data)
        self.assertIn(b"id=\"IPT_locataire_prenom\"", response.data)
        self.assertIn(b"id=\"IPT_locataire_date_naissance\"", response.data)
        self.assertIn(b"name=\"dateNaissance\"", response.data)
        self.assertIn(b"id=\"SLT_locataire_sexe\"", response.data)
        self.assertIn(b"id=\"IPT_locataire_telephone\"", response.data)
        self.assertIn(b"id=\"IPT_locataire_email\"", response.data)

        with self.client.get("/static/js/Gestion_Bien.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"pageStatus", scriptResponse.data)
            self.assertIn(b"/api/properties", scriptResponse.data)
            self.assertIn(b"/api/etats-bien", scriptResponse.data)
            self.assertIn(b"/api/gestionnaires-bien", scriptResponse.data)
            self.assertIn(b"/api/locataires", scriptResponse.data)
            self.assertIn(b"dataset.urlInfo", scriptResponse.data)
            self.assertIn(b"tabIndex = 0", scriptResponse.data)
            self.assertIn(b"keydown", scriptResponse.data)
            self.assertIn(b"enregistrerGestionnaire", scriptResponse.data)
            self.assertIn(b"enregistrerLocataire", scriptResponse.data)
            self.assertIn(b"dateNaissance", scriptResponse.data)

        with self.client.get("/static/css/Gestion_Bien.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)

    def test_ajouterbien_page_links_matching_javascript(self):
        response = self.client.get("/ajouterbien.html")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/static/js/Ajouter_Bien.js", response.data)
        self.assertIn(b"/static/css/Ajouter_Bien.css", response.data)
        page = response.get_data(as_text=True)
        self.assertIn('id="IPT_nom"', page)
        self.assertIn('id="IPT_prixEur"', page)
        self.assertIn('id="TXT_description"', page)
        self.assertIn('for="SLT_adresse_bien"', page)
        self.assertIn('for="SLT_personne"', page)
        self.assertIn('for="SLT_ville"', page)
        self.assertIn(b"id=\"formulaire-bien\"", response.data)
        self.assertIn(b">Adresse</h2>", response.data)
        self.assertIn(b"id=\"SLT_adresse_bien\"", response.data)
        self.assertIn(b"id=\"adresseBienStatus\"", response.data)
        self.assertNotIn(b"id=\"IPT_adresse\"", response.data)
        self.assertIn(b"id=\"caracteristiques-title\"", response.data)
        self.assertEqual(response.data.count(b"<section class=\"box"), 4)
        self.assertIn("Caractéristiques du bien".encode("utf-8"), response.data)
        self.assertIn(b"id=\"IPT_surfaceM2\"", response.data)
        self.assertIn(b"id=\"IPT_nombre_chambres\"", response.data)
        self.assertIn(b"id=\"IPT_nombre_sanitaires\"", response.data)
        self.assertIn(b"id=\"IPT_nombre_salles_de_bain\"", response.data)
        self.assertIn(b"id=\"IPT_etage\"", response.data)
        self.assertIn(b"id=\"SLT_type_etage\"", response.data)
        self.assertIn(b"value=\"plain-pied\"", response.data)
        self.assertIn(b"value=\"plusieurs-etages\"", response.data)
        self.assertIn("Plusieurs étages".encode("utf-8"), response.data)
        self.assertLess(
            response.data.index(b"id=\"SLT_type_etage\""),
            response.data.index(b"role=\"group\""),
        )
        self.assertIn(b"id=\"IPT_garage\"", response.data)
        self.assertIn(b"id=\"IPT_garage_ferme\"", response.data)
        self.assertIn(b"id=\"IPT_grenier\"", response.data)
        self.assertIn(b"id=\"IPT_cave\"", response.data)
        self.assertIn(b"id=\"IPT_jardin\"", response.data)
        self.assertIn(b"id=\"assurance-title\"", response.data)
        self.assertIn(b">Assurance</h2>", response.data)
        self.assertIn(b"id=\"assurance-form\"", response.data)
        self.assertIn(b"id=\"IPT_numero_assure\"", response.data)
        self.assertIn(b"id=\"IPT_numero_contrat\"", response.data)
        self.assertIn(b"id=\"IPT_nom_agence\"", response.data)
        self.assertIn(b"id=\"IPT_adresse_agence\"", response.data)
        self.assertIn(b"id=\"SLT_personne\"", response.data)
        self.assertIn(b"id=\"proprioStatus\"", response.data)
        self.assertIn(b"id=\"enregistrement-global\"", response.data)
        self.assertIn(b"id=\"enregistrementGlobalStatus\"", response.data)
        self.assertIn(b">Enregistrer</button>", response.data)
        self.assertNotIn(b"Enregistrer le bien", response.data)
        self.assertNotIn("Enregistrer l’assurance".encode("utf-8"), response.data)
        self.assertLess(
            response.data.index(b"id=\"caracteristiques-title\""),
            response.data.index(b"id=\"assurance-title\""),
        )
        self.assertLess(
            response.data.index(b"id=\"assurance-title\""),
            response.data.index(b"id=\"enregistrement-global\""),
        )
        self.assertLess(
            response.data.index(b"id=\"form-title\""),
            response.data.index(b"id=\"caracteristiques-title\""),
        )
        self.assertLess(
            response.data.index(b"id=\"caracteristiques-title\""),
            response.data.index(b"id=\"IPT_surfaceM2\""),
        )
        self.assertIn(b"id=\"type-bien-title\"", response.data)
        self.assertIn(b"Type de bien", response.data)
        self.assertIn(b"id=\"types-bien-fieldset\"", response.data)
        self.assertIn(b"id=\"types-bien-list\"", response.data)
        self.assertIn(b"id=\"type-utilisation-title\"", response.data)
        self.assertIn("Type d’utilisation".encode("utf-8"), response.data)
        self.assertIn(b"id=\"types-utilisation-fieldset\"", response.data)
        self.assertIn(b"id=\"types-utilisation-list\"", response.data)
        self.assertLess(
            response.data.index(b"id=\"type-bien-title\""),
            response.data.index(b"id=\"type-utilisation-title\""),
        )
        self.assertLess(
            response.data.index(b"id=\"type-utilisation-title\""),
            response.data.index(b"id=\"form-title\""),
        )
        self.assertIn(b"id=\"ouvrir-adresse-modal\"", response.data)
        self.assertIn(b"Ajouter adresse", response.data)
        self.assertIn(b"id=\"adresse-modal\"", response.data)
        self.assertIn(b"id=\"adresse-form\"", response.data)
        self.assertIn(b"id=\"SLT_ville\"", response.data)
        self.assertIn(b"id=\"IPT_nom_rue\"", response.data)
        self.assertIn(b"id=\"IPT_numero_rue\"", response.data)
        self.assertIn(b"id=\"IPT_complement\"", response.data)
        self.assertIn(b"id=\"ouvrir-ville-modal\"", response.data)
        self.assertIn(b"id=\"popupVille\"", response.data)
        self.assertIn(b"id=\"formulaireVille\"", response.data)
        self.assertIn(b"Ajouter ville", response.data)
        self.assertIn(b"name=\"ville\"", response.data)
        self.assertIn(b"name=\"codePostal\"", response.data)
        self.assertIn('<input class="input" id="IPT_numero_rue" name="numeroRue" type="text" maxlength="20">', page)

        with self.client.get("/static/js/Ajouter_Bien.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"enregistrerGlobal", scriptResponse.data)
            self.assertIn(b"envoyerBien", scriptResponse.data)
            self.assertIn(b"envoyerAssurance", scriptResponse.data)
            self.assertIn(b"chargerAdressesBien", scriptResponse.data)
            self.assertIn(b"mettreAJourGarageFerme", scriptResponse.data)
            self.assertIn(b"chargerTypesBien", scriptResponse.data)
            self.assertIn(b"/api/types-bien", scriptResponse.data)
            self.assertIn(b"chargerTypesUtilisation", scriptResponse.data)
            self.assertIn(b"RDO_type_bien_", scriptResponse.data)
            self.assertIn(b"RDO_type_utilisation_", scriptResponse.data)
            self.assertIn(b"/api/types-utilisation", scriptResponse.data)
            self.assertIn(b"chargerVilles", scriptResponse.data)
            self.assertIn(b"enregistrerAdresse", scriptResponse.data)
            self.assertIn(b"/api/villes", scriptResponse.data)
            self.assertIn(b"/api/adresses", scriptResponse.data)
            self.assertIn(b"chargerProprios", scriptResponse.data)
            self.assertIn(b"/api/proprios", scriptResponse.data)
            self.assertIn(b"supprimerBien", scriptResponse.data)
            self.assertIn(b"reportValidity", scriptResponse.data)
            self.assertIn(b"/api/assurances", scriptResponse.data)
            self.assertIn(b"popupVille", scriptResponse.data)
            self.assertIn(b"showModal", scriptResponse.data)

        with self.client.get("/static/css/Ajouter_Bien.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)

    def test_nouvelle_intervention_page_links_matching_javascript(self):
        response = self.client.get("/nouvelleintervention.html")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/static/js/Nouvelle_Intervention.js", response.data)
        self.assertIn(b"/static/css/Nouvelle_Intervention.css", response.data)
        page = response.get_data(as_text=True)
        self.assertIn('for="SLT_bien"', page)
        self.assertIn('for="SLT_type_intervention"', page)
        self.assertEqual(response.data.count(b"<section class=\"column box\""), 2)
        self.assertIn(b"id=\"bien-title\"", response.data)
        self.assertIn(b">Bien</h2>", response.data)
        self.assertIn(b"id=\"SLT_bien\"", response.data)
        self.assertIn(b"name=\"bienId\"", response.data)
        self.assertIn(b"id=\"bien-status\"", response.data)
        self.assertIn(b"id=\"intervention-title\"", response.data)
        self.assertIn(b">Intervention</h2>", response.data)
        self.assertIn(b"id=\"SLT_type_intervention\"", response.data)
        self.assertIn(b"name=\"typeIntervention\"", response.data)
        self.assertIn(b"id=\"intervention-status\"", response.data)
        self.assertIn(b"href=\"/gestionbien.html\"", response.data)

        with self.client.get("/static/js/Nouvelle_Intervention.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"chargerBiens", scriptResponse.data)
            self.assertIn(b"chargerTypesIntervention", scriptResponse.data)
            self.assertIn(b"/api/properties", scriptResponse.data)
            self.assertIn(b"/api/types-intervention", scriptResponse.data)
            self.assertIn(b"property.name", scriptResponse.data)
            self.assertIn(b"property.address", scriptResponse.data)
            self.assertIn(b"typeIntervention.nom", scriptResponse.data)

        with self.client.get("/static/css/Nouvelle_Intervention.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)
            self.assertIn(b"#formulaire-intervention", styleResponse.data)

    def test_proprio_page_links_matching_javascript(self):
        response = self.client.get("/proprio.html")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/static/js/Proprietaire.js", response.data)
        self.assertIn(b"id=\"page-status\"", response.data)

        with self.client.get("/static/js/Proprietaire.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"pageStatus", scriptResponse.data)

    def test_gestion_locataires_page(self):
        response = self.client.get("/gestion-locataires.html")

        self.assertEqual(response.status_code, 200)
        page = response.get_data(as_text=True)
        self.assertIn('<div class="contenu-central column">', page)
        self.assertIn('<aside class="barre-laterale column is-one-quarter">', page)
        self.assertIn('<section class="box" aria-labelledby="titre-liste-locataires">', page)
        self.assertIn("Liste des locataires", page)
        self.assertIn("Gestion des Locataires | Immobilier-reel", page)
        self.assertIn("Ajouter un Locataire", page)
        self.assertIn('href="/gestionbien.html"', page)
        self.assertIn('id="statut-locataires"', page)
        self.assertIn('id="table-locataires"', page)
        self.assertIn('data-url-infos-locataire="/infos-locataire.html"', page)
        self.assertIn('id="corps-table-locataires"', page)
        self.assertIn("Identifiant BDD", page)
        self.assertIn("Nom", page)
        self.assertIn("Prénom", page)
        self.assertIn("Sexe", page)
        self.assertEqual(page.count("<th scope="), 4)
        self.assertIn("fontawesome-free@6.7.2", page)
        self.assertIn("/static/css/Gestion_Locataires.css", page)
        self.assertIn("/static/js/Gestion_Locataires.js", page)
        self.assertLess(
            page.index('<div class="contenu-central column">'),
            page.index('<section class="box"'),
        )

        with self.client.get("/static/js/Gestion_Locataires.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"chargerLocataires", scriptResponse.data)
            self.assertIn(b"dataset.urlInfosLocataire", scriptResponse.data)
            self.assertIn(b"setAttribute(\"role\", \"link\")", scriptResponse.data)
            self.assertIn(b"keydown", scriptResponse.data)
            self.assertIn(b"Enter", scriptResponse.data)
            self.assertIn(b"/api/locataires", scriptResponse.data)
            self.assertIn(b"fa-mars", scriptResponse.data)
            self.assertIn(b"fa-venus", scriptResponse.data)
            self.assertIn(b"fa-circle-question", scriptResponse.data)
            self.assertIn(b"textContent", scriptResponse.data)

        with self.client.get("/static/css/Gestion_Locataires.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)
            self.assertIn(b".titre-box", styleResponse.data)

    def test_infos_locataire_page(self):
        response = self.client.get("/infos-locataire.html")

        self.assertEqual(response.status_code, 200)
        page = response.get_data(as_text=True)
        self.assertIn('<h1 class="title">Informations du locataire</h1>', page)
        self.assertIn('<div class="contenu-central column">', page)
        self.assertIn('<aside class="barre-laterale column is-one-quarter">', page)
        self.assertIn('id="statut-infos-locataire"', page)
        self.assertIn('id="infos-locataire"', page)
        self.assertIn("Identité", page)
        self.assertIn("Contact", page)
        self.assertIn("Photo", page)
        self.assertIn("Location", page)
        self.assertIn('id="info-locataire-nom"', page)
        self.assertIn('id="info-locataire-prenom"', page)
        self.assertIn('id="info-locataire-date-naissance"', page)
        self.assertIn('id="info-locataire-sexe"', page)
        self.assertIn('id="info-locataire-telephone"', page)
        self.assertIn('id="info-locataire-email"', page)
        self.assertIn('class="photo-locataire has-text-centered has-text-grey"', page)
        self.assertEqual(page.count('<section class="box info-box'), 4)
        self.assertEqual(page.count("Fonctionnalité à venir."), 2)
        self.assertIn("Retour à la liste des locataires", page)
        self.assertIn("fontawesome-free@6.7.2", page)
        self.assertIn("/static/css/Infos_Locataire.css", page)
        self.assertIn("/static/js/Infos_Locataire.js", page)
        self.assertLess(
            page.index('id="titre-identite-locataire"'),
            page.index('id="titre-contact-locataire"'),
        )
        self.assertLess(
            page.index('id="titre-contact-locataire"'),
            page.index('id="titre-photo-locataire"'),
        )
        self.assertLess(
            page.index('id="titre-photo-locataire"'),
            page.index('id="titre-location-locataire"'),
        )

        with self.client.get("/static/js/Infos_Locataire.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"chargerInfosLocataire", scriptResponse.data)
            self.assertIn(b"/api/locataires", scriptResponse.data)
            self.assertIn(b"dateNaissance", scriptResponse.data)
            self.assertIn(b"document.title", scriptResponse.data)
            self.assertIn(b"fa-mars", scriptResponse.data)
            self.assertIn(b"fa-venus", scriptResponse.data)
            self.assertIn(b"fa-circle-question", scriptResponse.data)

        with self.client.get("/static/css/Infos_Locataire.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)
            self.assertIn(b".photo-locataire", styleResponse.data)
            self.assertIn(b".info-list", styleResponse.data)

    def test_base_hero_and_tabs(self):
        expectedPages = {
            "/": (
                "Accueil",
                "Consultez les biens enregistrés et ajoutez un nouveau bien à la plateforme.",
                "Accueil",
            ),
            "/gestionbien.html": (
                "Gestion des biens",
                "Consultez et gérez les biens de la plateforme.",
                "Bien",
            ),
            "/ajouterbien.html": (
                "Ajouter bien",
                "Renseignez les informations du bien à ajouter à la plateforme.",
                "Bien",
            ),
            "/nouvelleintervention.html": (
                "Nouvelle Intervention",
                "Sélectionnez le bien concerné et le type d’intervention effectuée.",
                "Bien",
            ),
            "/proprio.html": (
                "Propriétaires",
                "Cette page permettra de gérer les propriétaires de la plateforme.",
                "Propriétaire",
            ),
            "/gestion-locataires.html": (
                "Gestion des Locataires",
                "Consultez la liste des locataires de la plateforme.",
                "Locataires",
            ),
            "/infos-locataire.html": (
                "Informations du locataire",
                "Consultez les informations personnelles et les locations du locataire.",
                "Locataires",
            ),
        }
        for path, (pageTitle, pageSubtitle, activeLabel) in expectedPages.items():
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                page = response.get_data(as_text=True)
                self.assertIn('<header class="hero is-primary">', page)
                self.assertIn('<button class="button is-small is-light" type="button" disabled>Paramètres</button>', page)
                self.assertNotIn('href="#"', page)
                self.assertIn("bulma@1.0.2/css/bulma.min.css", page)
                self.assertIn("/static/css/Base.css", page)
                self.assertIn('class="barre-laterale column is-one-quarter"', page)
                self.assertIn('class="contenu-central column"', page)
                self.assertIn('class="titre-box"', page)
                self.assertNotIn('<style', page)
                self.assertNotIn('<script>', page)
                self.assertEqual(page.count('<h1'), 1)
                self.assertEqual(page.count('<title>'), 1)
                self.assertIn(f'<h1 class="title">{pageTitle}</h1>', page)
                self.assertIn(f'<p class="subtitle">{pageSubtitle}</p>', page)
                for label in ("Accueil", "Bien", "Propriétaire", "Locataires"):
                    self.assertIn(f">{label}</a></li>", page)
                self.assertEqual(page.count("is-active"), 1)
                self.assertIsNotNone(re.search(
                    rf'<li class="is-active"><a href="[^"]*">{activeLabel}</a></li>',
                    page,
                ))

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

    def test_property_locataire_assignment_api(self):
        createResponse = self.client.post("/api/properties", json=self.propertyData)
        propertyId = createResponse.get_json()["id"]
        firstLocataireId = self.create_locataire()
        secondLocataireId = self.create_locataire(
            nom="Martin",
            prenom="Bob",
            email="bob.martin@example.com",
        )
        endpoint = f"/api/properties/{propertyId}/affectations-locataires"

        firstResponse = self.client.post(
            endpoint,
            json={"locataireId": firstLocataireId, "dateDebut": "2026-01-01"},
        )
        self.assertEqual(firstResponse.status_code, 201)
        self.assertEqual(firstResponse.get_json()["locataireId"], firstLocataireId)
        self.assertIsNone(firstResponse.get_json()["dateFin"])

        secondResponse = self.client.post(
            endpoint,
            json={"locataireId": secondLocataireId, "dateDebut": "2026-02-01"},
        )
        self.assertEqual(secondResponse.status_code, 201)

        getResponse = self.client.get(f"/api/properties/{propertyId}")
        self.assertEqual(getResponse.get_json()["locataireId"], secondLocataireId)
        historyResponse = self.client.get(endpoint)
        history = historyResponse.get_json()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["locataireId"], secondLocataireId)
        self.assertIsNone(history[0]["dateFin"])
        self.assertEqual(history[1]["locataireId"], firstLocataireId)
        self.assertEqual(history[1]["dateFin"], "2026-02-01")

    def test_property_assignment_rejects_unknown_locataire(self):
        createResponse = self.client.post("/api/properties", json=self.propertyData)
        propertyId = createResponse.get_json()["id"]

        response = self.client.post(
            f"/api/properties/{propertyId}/affectations-locataires",
            json={"locataireId": 999, "dateDebut": "2026-01-01"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("locataire", response.get_json()["error"])
        self.assertIsNone(
            self.client.get(f"/api/properties/{propertyId}").get_json()["locataireId"]
        )

    def test_property_update_rejects_legacy_locataire_assignment(self):
        createResponse = self.client.post("/api/properties", json=self.propertyData)
        propertyId = createResponse.get_json()["id"]

        response = self.client.put(
            f"/api/properties/{propertyId}",
            json={**self.propertyData, "locataireId": 1},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("affectations-locataires", response.get_json()["error"])

    def test_property_gestionnaire_assignment_api(self):
        createResponse = self.client.post("/api/properties", json=self.propertyData)
        propertyId = createResponse.get_json()["id"]
        firstGestionnaire = self.client.post(
            "/api/gestionnaires-bien",
            json={"nom": "Agence Centre", "adresse": "1 rue du Centre"},
        ).get_json()
        secondGestionnaire = self.client.post(
            "/api/gestionnaires-bien",
            json={"nom": "Agence Nord", "adresse": "2 rue du Nord"},
        ).get_json()
        endpoint = f"/api/properties/{propertyId}/affectations-gestionnaires"

        firstResponse = self.client.post(
            endpoint,
            json={
                "gestionnaireId": firstGestionnaire["id"],
                "dateDebut": "2026-01-01",
                "numeroContrat": "CT-001",
            },
        )
        self.assertEqual(firstResponse.status_code, 201)
        secondResponse = self.client.post(
            endpoint,
            json={
                "gestionnaireId": secondGestionnaire["id"],
                "dateDebut": "2026-02-01",
                "numeroContrat": "CT-002",
            },
        )
        self.assertEqual(secondResponse.status_code, 201)

        propertyResponse = self.client.get(f"/api/properties/{propertyId}")
        self.assertEqual(
            propertyResponse.get_json()["gestionnaireBienId"],
            secondGestionnaire["id"],
        )
        history = self.client.get(endpoint).get_json()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]["numeroContrat"], "CT-002")
        self.assertIsNone(history[0]["dateFin"])
        self.assertEqual(history[1]["dateFin"], "2026-02-01")

    def test_property_interventions_api(self):
        createResponse = self.client.post("/api/properties", json=self.propertyData)
        propertyId = createResponse.get_json()["id"]
        endpoint = f"/api/properties/{propertyId}/interventions"

        self.assertEqual(self.client.get(endpoint).get_json(), [])
        invalidResponse = self.client.post(
            endpoint,
            json={"typeIntervention": "Plomberie", "dateIntervention": "01/01/2026"},
        )
        self.assertEqual(invalidResponse.status_code, 400)

        createInterventionResponse = self.client.post(
            endpoint,
            json={
                "typeIntervention": "Plomberie",
                "description": "Remplacement du robinet",
                "dateIntervention": "2026-01-15",
                "cout": 120.5,
                "statut": "terminée",
                "prestataire": "Martin Plomberie",
            },
        )
        self.assertEqual(createInterventionResponse.status_code, 201)
        createdIntervention = createInterventionResponse.get_json()
        self.assertEqual(createdIntervention["bienId"], propertyId)
        self.assertEqual(createdIntervention["cout"], 120.5)
        self.assertEqual(self.client.get(endpoint).get_json(), [createdIntervention])

    def test_property_history_with_unknown_property_returns_404(self):
        response = self.client.get(f"/api/properties/{'0' * 32}/interventions")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json(), {"error": "Bien introuvable."})

    def test_proprio_list_api(self):
        emptyResponse = self.client.get("/api/proprios")
        self.assertEqual(emptyResponse.status_code, 200)
        self.assertEqual(emptyResponse.get_json(), [])

        martinId = self.create_proprio("Martin", "Bob")
        durandId = self.create_proprio("Durand", "Alice")

        response = self.client.get("/api/proprios")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            [
                {"id": durandId, "nom": "Durand", "prenom": "Alice"},
                {"id": martinId, "nom": "Martin", "prenom": "Bob"},
            ],
        )

    def test_locataire_creation_api(self):
        locataireData = {
            "nom": "Dupont",
            "prenom": "Jean",
            "dateNaissance": "2000-01-31",
            "sexe": "M",
            "telephone": "0612345678",
            "email": "jean.dupont@example.com",
        }

        response = self.client.post("/api/locataires", json=locataireData)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.get_json(),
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
        with self.app.extensions["locataire_dao"].connect() as connection:
            nombreLocataires = connection.execute(
                "SELECT COUNT(*) FROM locataire"
            ).fetchone()[0]
        self.assertEqual(nombreLocataires, 1)

    def test_locataire_list_api(self):
        emptyResponse = self.client.get("/api/locataires")
        self.assertEqual(emptyResponse.status_code, 200)
        self.assertEqual(emptyResponse.get_json(), [])

        martinId = self.create_locataire("Martin", "Bob", "M", "0611111111", "bob.martin@example.com")
        durandId = self.create_locataire("Durand", "Alice", "F", "0622222222", "alice.durand@example.com")

        response = self.client.get("/api/locataires")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            [
                {"id": durandId, "nom": "Durand", "prenom": "Alice", "dateNaissance": None, "sexe": "F", "telephone": "0622222222", "email": "alice.durand@example.com"},
                {"id": martinId, "nom": "Martin", "prenom": "Bob", "dateNaissance": None, "sexe": "M", "telephone": "0611111111", "email": "bob.martin@example.com"},
            ],
        )

    def test_locataire_get_api(self):
        locataireId = self.create_locataire(dateNaissance="1990-05-20")

        response = self.client.get(f"/api/locataires/{locataireId}")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            {
                "id": locataireId,
                "nom": "Dupont",
                "prenom": "Jean",
                "dateNaissance": "1990-05-20",
                "sexe": "M",
                "telephone": "0612345678",
                "email": "jean.dupont@example.com",
            },
        )
        self.assertEqual(self.client.get("/api/locataires/999").status_code, 404)
        self.assertEqual(
            self.client.get("/api/locataires/999").get_json(),
            {"error": "Locataire introuvable."},
        )

    def test_missing_locataire_payload_returns_400(self):
        response = self.client.post("/api/locataires", json={})

        self.assertEqual(response.status_code, 400)
        self.assertIn("nom", response.get_json()["error"])

    def test_infobien_page_shows_address_and_street(self):
        createResponse = self.client.post("/api/properties", json=self.propertyData)
        self.assertEqual(createResponse.status_code, 201)
        propertyId = createResponse.get_json()["id"]

        response = self.client.get(f"/infobien.html?id={propertyId}")

        self.assertEqual(response.status_code, 200)
        page = response.get_data(as_text=True)
        self.assertIn('<h1 class="title">5 place du Marché, 33000 Bordeaux</h1>', page)
        self.assertIn('<p class="subtitle">5 place du Marché</p>', page)
        self.assertIn("/static/js/Info_Bien.js", page)
        self.assertIn("/static/css/Info_Bien.css", page)
        self.assertIn('id="page-status"', page)
        self.assertIn('id="infos-bien"', page)
        self.assertIn('class="barre-laterale column is-one-quarter"', page)
        self.assertIn('class="contenu-central column"', page)
        self.assertIn('class="titre-box"', page)
        self.assertIn('for="SLT_locataire"', page)
        self.assertEqual(page.count('<section class="column is-half box"'), 5)
        for title in (
            "État du bien",
            "Propriétaire",
            "Locataire",
            "Gestionnaire de biens",
            "Caractéristiques techniques",
        ):
            self.assertIn(f">{title}</h2>", page)
        self.assertIn('id="info-nom"', page)
        self.assertIn('id="info-prix"', page)
        self.assertIn('id="info-surface"', page)
        self.assertIn('id="info-description"', page)
        self.assertIn('id="info-etat"', page)
        self.assertIn('id="info-proprietaire"', page)
        self.assertIn('id="info-locataire-nom"', page)
        self.assertIn('id="info-locataire-sexe"', page)
        self.assertIn('id="info-locataire-telephone"', page)
        self.assertIn('id="info-locataire-email"', page)
        self.assertIn('id="info-gestionnaire"', page)
        self.assertIn('id="info-numero-contrat"', page)
        self.assertIn('id="ouvrir-locataire-modal"', page)
        self.assertIn("Ajouter locataire", page)
        self.assertIn('id="locataire-modal"', page)
        self.assertIn("Ajouter un locataire", page)
        self.assertIn('id="SLT_locataire"', page)
        self.assertIn('id="enregistrer-locataire"', page)
        self.assertIn("Retour à la gestion des biens", page)
        self.assertEqual(page.count("is-active"), 1)

        with self.client.get("/static/js/Info_Bien.js") as scriptResponse:
            self.assertEqual(scriptResponse.status_code, 200)
            self.assertIn(b"pageStatus", scriptResponse.data)
            self.assertIn(b"/api/etats-bien", scriptResponse.data)
            self.assertIn(b"/api/locataires", scriptResponse.data)
            self.assertIn(b"afficherRelations", scriptResponse.data)
            self.assertIn(b"enregistrerLocataire", scriptResponse.data)
            self.assertIn(b"locataireId", scriptResponse.data)
            self.assertIn(b"affectations-locataires", scriptResponse.data)
            self.assertIn(b"POST", scriptResponse.data)

        with self.client.get("/static/css/Info_Bien.css") as styleResponse:
            self.assertEqual(styleResponse.status_code, 200)

    def test_infobien_with_unknown_property_returns_404(self):
        response = self.client.get(f"/infobien.html?id={'0' * 32}")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json(), {"error": "Bien introuvable."})

    def test_infobien_with_invalid_identifier_returns_400(self):
        response = self.client.get("/infobien.html?id=invalid-id")

        self.assertEqual(response.status_code, 400)
        self.assertIn("Identifiant", response.get_json()["error"])

    def test_infobien_without_identifier_returns_400(self):
        response = self.client.get("/infobien.html")

        self.assertEqual(response.status_code, 400)
        self.assertIn("Identifiant", response.get_json()["error"])

    def test_gestionnaire_bien_creation_api(self):
        gestionnaireData = {
            "nom": "Dupont",
            "adresse": "12 rue des Agences, 75001 Paris",
        }

        response = self.client.post("/api/gestionnaires-bien", json=gestionnaireData)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.get_json(),
            {
                "id": 1,
                "nom": "Dupont",
                "adresse": "12 rue des Agences, 75001 Paris",
            },
        )
        with self.app.extensions["gestionnaire_bien_dao"].connect() as connection:
            nombreGestionnaires = connection.execute(
                "SELECT COUNT(*) FROM gestionnaireBien"
            ).fetchone()[0]
        self.assertEqual(nombreGestionnaires, 1)

    def test_gestionnaire_bien_list_api(self):
        emptyResponse = self.client.get("/api/gestionnaires-bien")
        self.assertEqual(emptyResponse.status_code, 200)
        self.assertEqual(emptyResponse.get_json(), [])

        self.client.post(
            "/api/gestionnaires-bien",
            json={"nom": "Martin", "adresse": "5 rue de Paris, 75001 Paris"},
        )
        self.client.post(
            "/api/gestionnaires-bien",
            json={"nom": "Durand", "adresse": "12 rue des Agences, 75001 Paris"},
        )

        response = self.client.get("/api/gestionnaires-bien")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [gestionnaire["nom"] for gestionnaire in response.get_json()],
            ["Durand", "Martin"],
        )

    def test_missing_gestionnaire_payload_returns_400(self):
        response = self.client.post("/api/gestionnaires-bien", json={})

        self.assertEqual(response.status_code, 400)
        self.assertIn("nom", response.get_json()["error"])

    def test_assurance_creation_api(self):
        personneId = self.create_proprio()
        assuranceData = {
            "numeroAssure": "ASS-001",
            "numeroContrat": "CT-2025-01",
            "nomAgence": " Agence Centre ",
            "adresseAgence": "12 rue des Agences, 75001 Paris",
            "personneId": personneId,
        }

        response = self.client.post("/api/assurances", json=assuranceData)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.get_json(),
            {
                "id": 1,
                "numeroAssure": "ASS-001",
                "numeroContrat": "CT-2025-01",
                "nomAgence": "Agence Centre",
                "adresseAgence": "12 rue des Agences, 75001 Paris",
                "personneId": personneId,
            },
        )
        with self.app.extensions["assurance_dao"].connect() as connection:
            nombreAssurances = connection.execute(
                "SELECT COUNT(*) FROM assurancesProprietaireNonOccupant"
            ).fetchone()[0]
        self.assertEqual(nombreAssurances, 1)

    def test_assurance_with_unknown_proprio_returns_400(self):
        response = self.client.post(
            "/api/assurances",
            json={
                "numeroAssure": "ASS-001",
                "numeroContrat": "CT-2025-01",
                "nomAgence": "Agence Centre",
                "adresseAgence": "12 rue des Agences, 75001 Paris",
                "personneId": 999,
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("propriétaire", response.get_json()["error"])

    def test_missing_assurance_payload_returns_400(self):
        response = self.client.post("/api/assurances", json={})

        self.assertEqual(response.status_code, 400)
        self.assertIn("numeroAssure", response.get_json()["error"])

    def test_property_type_list_api(self):
        response = self.client.get("/api/types-bien")

        self.assertEqual(response.status_code, 200)
        typesBien = response.get_json()
        self.assertEqual(
            [typeBien["nom"] for typeBien in typesBien],
            ["Appartement", "Local commercial", "Maison", "Terrain"],
        )
        self.assertTrue(all(typeBien["id"] > 0 for typeBien in typesBien))

    def test_intervention_type_list_api(self):
        response = self.client.get("/api/types-intervention")

        self.assertEqual(response.status_code, 200)
        typesIntervention = response.get_json()
        self.assertEqual(
            [typeIntervention["nom"] for typeIntervention in typesIntervention],
            [
                "Autres",
                "Chauffage",
                "Nettoyage",
                "Peinture",
                "Plomberie",
                "Serrurerie",
                "Électricité",
            ],
        )
        self.assertTrue(all(typeIntervention["id"] > 0 for typeIntervention in typesIntervention))

    def test_utilisation_type_list_api(self):
        response = self.client.get("/api/types-utilisation")

        self.assertEqual(response.status_code, 200)
        typesUtilisation = response.get_json()
        self.assertEqual(
            [typeUtilisation["nom"] for typeUtilisation in typesUtilisation],
            [
                "Location meublée",
                "Location nue",
                "Logement principal",
                "Maison secondaire",
            ],
        )
        self.assertTrue(all(typeUtilisation["id"] > 0 for typeUtilisation in typesUtilisation))

    def test_etat_bien_list_api(self):
        response = self.client.get("/api/etats-bien")

        self.assertEqual(response.status_code, 200)
        etatsBien = response.get_json()
        self.assertEqual(
            [etatBien["nom"] for etatBien in etatsBien],
            ["Occupée", "Non occupée", "En travaux", "En rénovation"],
        )
        self.assertTrue(all(etatBien["id"] > 0 for etatBien in etatsBien))

    def test_city_list_api(self):
        emptyResponse = self.client.get("/api/villes")
        self.assertEqual(emptyResponse.status_code, 200)
        self.assertEqual(emptyResponse.get_json(), [])

        parisId = self.create_city("Paris", "75001")
        lyonId = self.create_city("Lyon", "69000")

        response = self.client.get("/api/villes")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            [
                {"id": lyonId, "nom": "Lyon", "codePostal": "69000"},
                {"id": parisId, "nom": "Paris", "codePostal": "75001"},
            ],
        )

    def test_address_creation_api(self):
        villeId = self.create_city("Paris", "75001")
        adresseData = {
            "villeId": villeId,
            "nomRue": "rue de Paris",
            "numeroRue": "10",
            "complement": " Appartement 4B ",
        }

        response = self.client.post("/api/adresses", json=adresseData)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.get_json(),
            {
                "id": 1,
                "villeId": villeId,
                "nomRue": "rue de Paris",
                "numeroRue": "10",
                "complement": "Appartement 4B",
            },
        )
        with self.app.extensions["adresse_dao"].connect() as connection:
            nombreAdresses = connection.execute(
                "SELECT COUNT(*) FROM adresses"
            ).fetchone()[0]
        self.assertEqual(nombreAdresses, 1)

    def test_formatted_address_list_api(self):
        emptyResponse = self.client.get("/api/adresses")
        self.assertEqual(emptyResponse.status_code, 200)
        self.assertEqual(emptyResponse.get_json(), [])

        villeId = self.create_city("Paris", "75001")
        createResponse = self.client.post(
            "/api/adresses",
            json={
                "villeId": villeId,
                "nomRue": "rue de Paris",
                "numeroRue": "10",
                "complement": "Appartement 4B",
            },
        )
        self.assertEqual(createResponse.status_code, 201)

        response = self.client.get("/api/adresses")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            [
                {
                    "id": 1,
                    "libelle": "10 rue de Paris, Appartement 4B, 75001 Paris",
                }
            ],
        )

    def test_address_with_unknown_city_returns_400(self):
        response = self.client.post(
            "/api/adresses",
            json={
                "villeId": 999,
                "nomRue": "rue de Paris",
                "numeroRue": "10",
                "complement": "",
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("ville", response.get_json()["error"])

    def test_missing_address_payload_returns_400(self):
        response = self.client.post("/api/adresses", json={})

        self.assertEqual(response.status_code, 400)
        self.assertIn("villeId", response.get_json()["error"])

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
