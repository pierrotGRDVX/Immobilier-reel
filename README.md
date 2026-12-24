# Immobilier-reel

Plateforme de gestion de biens immobiliers avec Flask, HTML et JavaScript.

## Architecture

- `code/routage/app.py` : serveur Flask, enregistrement des blueprints et gestion des erreurs.
- `code/routage/page_routes.py` : routes des pages HTML (accueil, gestion bien, info bien, ajouter bien, proprio, gestion des locataires, fiche locataire).
- `code/routage/bien_routes.py` : routes de l’API CRUD des biens et de liste des types de bien, d’utilisation et des états de bien.
- `code/routage/historique_routes.py` : routes des interventions et des historiques de locataires et gestionnaires.
- `code/routage/adresse_routes.py` : routes de liste des villes et des adresses, et de création des adresses.
- `code/routage/assurance_routes.py` : route de création des assurances.
- `code/routage/proprio_routes.py` : route de liste des propriétaires.
- `code/routage/locataire_routes.py` : routes de création, de liste et de consultation des locataires.
- `code/routage/gestionnaire_routes.py` : routes de création et de liste des gestionnaires de biens.
- `code/base_de_donnees/dto/property_dto.py` : validation et sérialisation des biens.
- `code/base_de_donnees/dto/ville_dto.py`, `adresse_dto.py`, `adresse_formatee_dto.py`, `type_bien_dto.py`, `type_utilisation_dto.py`, `etat_bien_dto.py`, `proprio_dto.py`, `assurance_dto.py`, `locataire_dto.py`, `gestionnaire_bien_dto.py`, `type_intervention_dto.py`, `intervention_dto.py`, `affectation_locataire_dto.py` et `affectation_gestionnaire_dto.py` : validation et sérialisation des données métier.
- `code/base_de_donnees/dao/property_dao.py` : persistance SQLite des biens et import unique des anciens fichiers JSON.
- `code/base_de_donnees/dao/sqlite_dao.py`, `ville_dao.py`, `adresse_dao.py`, `type_bien_dao.py`, `type_utilisation_dao.py`, `etat_bien_dao.py`, `proprio_dao.py`, `assurance_dao.py`, `locataire_dao.py`, `gestionnaire_bien_dao.py`, `type_intervention_dao.py`, `intervention_dao.py`, `affectation_locataire_dao.py` et `affectation_gestionnaire_dao.py` : schéma SQLite et persistance des données métier.
- `code/front_end/templates/Base.html` : structure commune des pages (hero Bulma, onglets, pied de page).
- `code/front_end/static/css/Base.css` : styles partagés par toutes les pages.
- `code/front_end/templates/Accueil.html` : interface de la page d’accueil.
- `code/front_end/static/js/Accueil.js` : script associé à `Accueil.html`.
- `code/front_end/static/css/Accueil.css` : styles de la page d’accueil.
- `code/front_end/templates/Gestion_Bien.html`, `Info_Bien.html`, `Ajouter_Bien.html`, `Nouvelle_Intervention.html` et `Proprietaire.html` : autres pages, avec leurs scripts et styles associés.
- `code/front_end/templates/Gestion_Locataires.html` : liste des locataires, avec `Gestion_Locataires.js` et `Gestion_Locataires.css`.
- `code/front_end/templates/Infos_Locataire.html` : fiche d’un locataire, avec `Infos_Locataire.js` et `Infos_Locataire.css`.

`Gestion_Bien.html` affiche un tableau des biens enregistrés avec trois colonnes : l’adresse du bien, son statut d’occupation (Occupé : Oui/Non) et son état (En état, En rénovation ou En travaux). Les états de bien initiaux sont Occupée, Non occupée, En travaux et En rénovation, stockés dans la table `etatsBien`. La colonne « Occupé » affiche « Oui » lorsque l’état est « Occupée », « Non » sinon. La colonne « État » affiche « En état » pour les états « Occupée » et « Non occupée », « En travaux » pour « En travaux » et « En rénovation » pour « En rénovation ». Un clic sur une ligne du tableau ouvre `/infobien.html?id=<identifiant>` avec le template `Info_Bien.html` : le titre du hero est l’adresse du bien, le sous-titre sa rue (premier segment de l’adresse avant la virgule), et le script `Info_Bien.js` charge le nom, le prix, la superficie, la description et l’état du bien. La page `Info_Bien.html` répartit ces informations dans cinq box : « État du bien », « Propriétaire », « Locataire », « Gestionnaire de biens » et « Caractéristiques techniques ». Lorsqu’aucun locataire n’est affecté, la box « Locataire » propose un bouton « Ajouter locataire » qui ouvre une modale « Ajouter un locataire » avec un Select des locataires enregistrés ; « Enregistrer » affecte le locataire au bien via `POST /api/properties/<id>/affectations-locataires` avec `locataireId` et `dateDebut`. Les relations avec le propriétaire ne sont pas encore enregistrées avec le bien ; sa zone affiche donc « Non renseigné ». L’historique des gestionnaires est disponible via l’API, mais sa box n’est pas encore connectée à ces endpoints. La barre latérale contient un lien « Ajouter bien » vers `/ajouterbien.html` et un lien « Nouvelle intervention » vers `/nouvelleintervention.html`, un bouton « Ajouter gestionnaire de biens » qui ouvre une pop-up « Gestionnaire de biens » (nom et adresse, enregistrés dans la table `gestionnaireBien` via `POST /api/gestionnaires-bien`), et un bouton « Ajouter locataire » qui ouvre une pop-up de création d’un locataire (nom, prénom, date de naissance facultative, sexe, téléphone, email) via `POST /api/locataires`. Cette page présente une première box contenant les radios « Type de bien » et « Type d’utilisation », puis une box « Adresse » avec un `Select` des adresses enregistrées. Les options sont formatées à la française, par exemple `10 rue de Paris, Appartement 4B, 75001 Paris`, et le libellé sélectionné alimente le champ `address` lors de l’enregistrement du bien. La liste est rechargée après chaque création via la pop-up « Ajouter adresse ». Une troisième box « Caractéristiques du bien » contient la superficie totale, les nombres de chambres, sanitaires et salles de bain, l’étage du bien en texte libre, un Select « Plain-pied / Plusieurs étages », ainsi que les cases Garage, Grenier, Cave, Garage fermé et Jardin. « Garage fermé » est activé uniquement si « Garage » est coché. Seule la superficie est actuellement envoyée à l’API avec les autres informations existantes du bien. Les types de bien initiaux sont Appartement, Maison, Terrain et Local commercial ; les types d’utilisation initiaux sont Location nue, Location meublée, Logement principal et Maison secondaire. Les sélections de type de bien et d’utilisation ne sont pas encore enregistrées avec le bien. Une quatrième box « Assurance » permet de saisir les numéros d’assuré et de contrat, le nom et l’adresse de l’agence, puis de choisir la personne liée dans les propriétaires chargés depuis `proprio`. Son formulaire indépendant enregistre l’assurance dans `assurancesProprietaireNonOccupant` avec la clé étrangère `personneId`. Un bouton final unique « Enregistrer » valide les deux formulaires avec `reportValidity()`, envoie le bien puis l’assurance, et réinitialise les formulaires en cas de succès. Si l’assurance échoue après la création du bien, le script tente de supprimer ce bien via l’API avant de permettre un nouvel essai.
- `code/tests/` : tests du DTO, du DAO et des routes Flask.

L’en-tête commun est un hero [Bulma](https://bulma.io) (chargé via CDN) avec un bouton « Paramètres » désactivé en haut à droite et les onglets Accueil, Bien, Propriétaire et Locataires en bas. Le titre (`pageTitle`) et le sous-titre (`pageSubtitle`) du hero sont fournis par chaque route de `page_routes.py` via `render_template`. Chaque page enfant définit `{% set activeTab = "..." %}` pour surligner son onglet actif.

Les biens sont enregistrés dans la table SQLite `biens`. Sauvegarder `code/base_de_donnees/bdd_imo.db` avant le premier démarrage avec cette version. Les anciens fichiers `biens/<identifiant>/property.json` sont ensuite importés une seule fois dans SQLite, avec leur éventuel locataire actuel. Les fichiers JSON sont conservés comme sauvegarde mais ne sont plus lus après cet import.

Les interventions sont stockées dans `interventions`. Les historiques des relations sont stockés dans `affectationsLocataires` et `affectationsGestionnaires` : une seule affectation active est autorisée par bien et par type de relation. Les identifiants `locataireId` et `gestionnaireBienId` renvoyés par l’API des biens sont calculés depuis ces affectations actives, sans être dupliqués dans `biens`.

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
| `DELETE` | `/api/properties/<id>` | Supprimer un bien et son historique |
| `GET` | `/api/properties/<id>/interventions` | Lister les interventions d’un bien |
| `POST` | `/api/properties/<id>/interventions` | Ajouter une intervention |
| `GET` | `/api/properties/<id>/affectations-locataires` | Lister l’historique des locataires |
| `POST` | `/api/properties/<id>/affectations-locataires` | Affecter un nouveau locataire |
| `GET` | `/api/properties/<id>/affectations-gestionnaires` | Lister l’historique des gestionnaires |
| `POST` | `/api/properties/<id>/affectations-gestionnaires` | Affecter un nouveau gestionnaire |
| `GET` | `/api/types-bien` | Lister les types de bien |
| `GET` | `/api/types-utilisation` | Lister les types d’utilisation |
| `GET` | `/api/types-intervention` | Lister les types d’intervention |
| `GET` | `/api/etats-bien` | Lister les états de bien |
| `GET` | `/api/villes` | Lister les villes et leurs codes postaux |
| `GET` | `/api/adresses` | Lister les adresses formatées à la française |
| `POST` | `/api/adresses` | Créer une adresse |
| `GET` | `/api/proprios` | Lister les propriétaires |
| `POST` | `/api/assurances` | Créer une assurance liée à un propriétaire |
| `GET` | `/api/locataires` | Lister les locataires |
| `GET` | `/api/locataires/<id>` | Consulter un locataire |
| `POST` | `/api/locataires` | Créer un locataire |
| `GET` | `/api/gestionnaires-bien` | Lister les gestionnaires de biens |
| `POST` | `/api/gestionnaires-bien` | Créer un gestionnaire de biens |

Exemple de corps JSON pour `POST /api/adresses` :

```json
{
  "villeId": 1,
  "nomRue": "rue de Paris",
  "numeroRue": "10",
  "complement": "Appartement 4B"
}
```

Exemple de corps JSON pour `POST /api/locataires` :

```json
{
  "nom": "Dupont",
  "prenom": "Jean",
  "dateNaissance": "2000-01-31",
  "sexe": "M",
  "telephone": "0612345678",
  "email": "jean.dupont@example.com"
}
```

`dateNaissance` est facultative et utilise le format ISO `AAAA-MM-JJ` dans les échanges API ; la fiche l’affiche au format `JJ/MM/AAAA`.

Exemple de corps JSON pour `POST /api/gestionnaires-bien` :

```json
{
  "nom": "Dupont",
  "adresse": "12 rue des Agences, 75001 Paris"
}
```

Exemple de corps JSON pour `POST` et `PUT` sur les biens :

```json
{
  "name": "Appartement centre-ville",
  "address": "10 rue de Paris, 75001 Paris",
  "priceEur": 250000,
  "surfaceM2": 75,
  "description": "Appartement lumineux"
}
```

Les dates des interventions et des affectations utilisent le format ISO `YYYY-MM-DD`. Pour une affectation, `dateDebut` doit être postérieure à l’affectation active. Lors d’un changement, `dateFin` est renseignée automatiquement sur l’ancienne ligne ; elle est **exclusive**, ce qui permet à l’ancienne affectation de finir le jour où la nouvelle commence. Les anciens `PUT /api/properties/<id>` contenant `locataireId` sont refusés afin d’éviter une double source de vérité.

Exemple de corps JSON pour `POST /api/properties/<id>/interventions` :

```json
{
  "typeIntervention": "Plomberie",
  "description": "Remplacement du robinet",
  "dateIntervention": "2026-01-15",
  "cout": 120.5,
  "statut": "terminée",
  "prestataire": "Martin Plomberie"
}
```

Exemple de corps JSON pour `POST /api/properties/<id>/affectations-locataires` :

```json
{
  "locataireId": 1,
  "dateDebut": "2026-02-01"
}
```

Exemple de corps JSON pour `POST /api/properties/<id>/affectations-gestionnaires` :

```json
{
  "gestionnaireId": 1,
  "dateDebut": "2026-02-01",
  "numeroContrat": "CT-2026-01"
}
```

## Nouvelle intervention

La page `/nouvelleintervention.html` présente une box « Bien » alimentée par `/api/properties` et une box « Intervention » alimentée par `/api/types-intervention`. Le référentiel initial contient Plomberie, Électricité, Chauffage, Serrurerie, Peinture, Nettoyage et Autres. Cette étape permet uniquement les deux sélections ; l’enregistrement de la nouvelle intervention n’est pas encore connecté au formulaire.

## Gestion des Locataires

La page `/gestion-locataires.html`, avec le template `Gestion_Locataires.html`, charge les locataires depuis `GET /api/locataires`. Sa première box centrale, « Liste des locataires », présente un tableau avec l’identifiant de la base de données, le nom, le prénom et le sexe. Le sexe est représenté par une icône Font Awesome : mars pour « M », venus pour « F » et un point d’interrogation pour toute autre valeur. Un libellé réservé aux lecteurs d’écran accompagne chaque icône. La page gère les états de chargement, de liste vide et d’erreur. Sa barre latérale contient un bouton « Ajouter un Locataire » qui renvoie vers la page de gestion des biens, où le formulaire d’ajout existant peut être ouvert.

### Fiche locataire

Un clic sur une ligne du tableau, ou les touches Entrée et Espace lorsqu’elle est focalisée, ouvre `/infos-locataire.html?id=<identifiant>` avec le template `Infos_Locataire.html`. Après chargement via `GET /api/locataires/<id>`, le hero et le titre du document affichent le nom et le prénom du locataire. La fiche présente les boxes « Identité », « Contact », « Photo » à côté de l’identité et « Location ». La photo et la liste des biens sous bail sont des emplacements réservés pour des développements ultérieurs. La date de naissance est affichée en `JJ/MM/AAAA`, ou « Non renseignée » si elle est absente.

## Convention HTML/JavaScript

Chaque page `code/front_end/templates/<nom>.html` doit être associée à un script `code/front_end/static/js/<nom>.js` portant exactement le même nom.

## Tests

Depuis la racine du projet :

```bash
python3 -m unittest discover -s code/tests -t code -v
```
