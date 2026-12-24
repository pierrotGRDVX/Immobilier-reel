import re
import unittest
from pathlib import Path

from flask import Flask, render_template


class PopupAdresseTemplateTest(unittest.TestCase):
    def setUp(self):
        dossierTemplates = Path(__file__).resolve().parents[1] / "front_end" / "templates"
        self.application = Flask(__name__, template_folder=str(dossierTemplates))

    def test_formulaire_adresse_contient_tous_les_champs(self):
        with self.application.test_request_context():
            pageHtml = render_template("templates situationel/popup-adresse.html")

        champsAttendus = (
            ("IPTNumeroRue", "numeroRue", "Numéro de rue", "3 bis"),
            ("IPTNomRue", "nomRue", "Nom de la rue", "rue de l’exemple"),
            ("IPTCodePostal", "codePostal", "Code postal", "49000"),
            ("IPTVille", "ville", "Ville", "Angers"),
            (
                "IPTComplementAdresse1",
                "complementAdresse1",
                "Complément d’adresse 1",
                "Résidence Contes de Flandres",
            ),
            (
                "IPTComplementAdresse2",
                "complementAdresse2",
                "Complément d’adresse 2",
                "BAT A - app303",
            ),
            (
                "IPTComplementAdresse3",
                "complementAdresse3",
                "Complément d’adresse 3",
                "Tout autre renseignement",
            ),
        )
        champsObligatoires = {"nomRue", "codePostal", "ville"}

        self.assertIn('id="popup-adresse" class="modal"', pageHtml)
        self.assertIn('class="modal-card-title">Nouvelle adresse</h2>', pageHtml)
        self.assertEqual(len(re.findall(r"<input\b", pageHtml)), len(champsAttendus))

        for identifiant, nom, libelle, exemple in champsAttendus:
            with self.subTest(champ=nom):
                labelHtml = f'<label class="label" for="{identifiant}">{libelle}</label>'
                self.assertIn(labelHtml, pageHtml)
                correspondance = re.search(
                    rf'<input\b[^>]*\bid="{identifiant}"[^>]*>',
                    pageHtml,
                )
                self.assertIsNotNone(correspondance)
                baliseChamp = correspondance.group(0)
                self.assertIn(f'name="{nom}"', baliseChamp)
                self.assertIn(f'placeholder="{exemple}"', baliseChamp)
                self.assertLess(pageHtml.index(labelHtml), pageHtml.index(baliseChamp))
                if nom in champsObligatoires:
                    self.assertRegex(baliseChamp, r"\brequired\b")
                else:
                    self.assertNotRegex(baliseChamp, r"\brequired\b")

        baliseCodePostal = re.search(
            r'<input\b[^>]*\bid="IPTCodePostal"[^>]*>',
            pageHtml,
        ).group(0)
        self.assertIn('pattern="[0-9]{5}"', baliseCodePostal)
        self.assertIn('minlength="5"', baliseCodePostal)
        self.assertIn('maxlength="5"', baliseCodePostal)
        self.assertIn('inputmode="numeric"', baliseCodePostal)
        self.assertIn(
            '<button class="button is-primary" type="submit">Enregistrer</button>',
            pageHtml,
        )
        self.assertLess(
            pageHtml.index('name="complementAdresse3"'),
            pageHtml.index(">Enregistrer</button>"),
        )


if __name__ == "__main__":
    unittest.main()
