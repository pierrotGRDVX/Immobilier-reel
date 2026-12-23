# Immobilier-reel

Plateforme de gestion de biens immobiliers avec Flask, HTML et JavaScript.

## Architecture

- `code/routage/app.py` : serveur Flask, enregistrement des blueprints et gestion des erreurs.
- `code/routage/page_routes.py` : routes des pages HTML (accueil, bien, ajouter bien, proprio).
- `code/routage/bien_routes.py` : routes de l’API CRUD des biens.
- `code/routage/proprio_routes.py` : blueprint réservé aux futures routes des propriétaires.
- `code/base_de_donnees/dto/property_dto.py` : validation et sérialisation des biens.
- `code/base_de_donnees/dao/property_dao.py` : persistance JSON et accès aux données.
- `code/front_end/templates/base.html` : structure commune des pages (hero Bulma, onglets, pied de page).
- `code/front_end/static/css/base.css` : styles partagés par toutes les pages.
- `code/front_end/templates/accueil.html` : interface de la page d’accueil.
- `code/front_end/static/js/accueil.js` : script associé à `accueil.html`.
- `code/front_end/static/css/accueil.css` : styles de la page d’accueil.
- `code/front_end/templates/bien.html`, `ajouterbien.html` et `proprio.html` : autres pages, avec leurs scripts et styles associés.

`bien.html` affiche une barre latérale avec un bouton « Ajouter bien » qui ouvre `ajouterbien.html` (formulaire d’ajout et script `ajouterbien.js` qui l’envoie à l’API).
- `code/tests/` : tests du DTO, du DAO et des routes Flask.

L’en-tête commun est un hero [Bulma](https://bulma.io) (chargé via CDN) avec un lien « Paramètres » en haut à droite et les onglets Accueil, Bien et Propriétaire en bas. Le titre (`pageTitle`) et le sous-titre (`pageSubtitle`) du hero sont fournis par chaque route de `page_routes.py` via `render_template`. Chaque page enfant définit `{% set activeTab = "..." %}` pour surligner son onglet actif.

Chaque bien est enregistré dans `biens/<identifiant>/property.json`.

## Installation et lancement

Depuis la racine du projet :

```bash
python3 -m venv /tmp/immobilier-reel-venv
source /tmp/immobilier-reel-venv/bin/activate
python3 -m pip install -r code/requirements.txt
cd code
python3 -m routage.app
```

Le serveur écoute uniquement sur `127.0.0.1:5000`. Ouvrir [la page d’accueil](http://127.0.0.1:5000) dans un navigateur.

## API

| Méthode | Route | Action |
| --- | --- | --- |
| `GET` | `/api/properties` | Lister les biens |
| `POST` | `/api/properties` | Créer un bien |
| `GET` | `/api/properties/<id>` | Consulter un bien |
| `PUT` | `/api/properties/<id>` | Modifier un bien |
| `DELETE` | `/api/properties/<id>` | Supprimer un bien |

Exemple de corps JSON pour `POST` et `PUT` :

```json
{
  "name": "Appartement centre-ville",
  "address": "10 rue de Paris, 75001 Paris",
  "priceEur": 250000,
  "surfaceM2": 75,
  "description": "Appartement lumineux"
}
```

## Convention HTML/JavaScript

Chaque page `code/front_end/templates/<nom>.html` doit être associée à un script `code/front_end/static/js/<nom>.js` portant exactement le même nom.

## Tests

Depuis la racine du projet :

```bash
python3 -m unittest discover -s code/tests -t code -v
```
