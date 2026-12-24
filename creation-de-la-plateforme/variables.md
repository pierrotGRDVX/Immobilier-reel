# Convention des variables

## Objectif et portée

Ce document définit les règles obligatoires de création, de nommage et d’utilisation des variables dans le projet. Il s’applique à chaque ajout, modification ou renommage d’une variable, quel que soit son emplacement dans `code/`.

Le serveur utilise Python avec Flask et l’interface utilise JavaScript. Les exemples conservent une syntaxe proche de JavaScript ; en Python, les noms de variables et d’attributs restent en `camelCase` conformément à cette convention.

## Règles de création

1. **Être compréhensible par un utilisateur français** : toutes les variables doivent être nommées avec des termes français ou des termes techniques couramment compris en français, sans jargon inutile.
2. **Autoriser certains termes anglais usuels et techniques** : des termes comme `cache`, `buffer`, `id` ou `URL` peuvent être utilisés lorsqu’ils sont très courants dans le code et immédiatement compréhensibles dans leur contexte technique.
3. **Assurer le suivi de la BDD jusqu’au DAO** : les variables doivent être utilisées de manière cohérente depuis la base de données jusqu’au DAO, avec une correspondance explicite entre les colonnes, les champs du DTO et les variables du code afin de faciliter leur suivi.
4. **Faire valider chaque nouvelle variable** : avant d’insérer une nouvelle variable dans le code, son nom et son usage doivent être soumis à l’utilisateur pour validation ; tant qu’ils ne sont pas validés, la variable ne doit pas être ajoutée.
5. **Donner un rôle précis** : une variable doit représenter une seule notion métier ou technique.
6. **Utiliser un nom explicite** : le nom doit permettre de comprendre la valeur portée sans lire tout le contexte.
7. **Limiter la portée** : déclarer la variable au plus près de son utilisation et dans le bloc le plus restreint possible.
8. **Privilégier l’immutabilité** : utiliser une constante lorsque la valeur ne doit pas être réassignée.
9. **Initialiser explicitement** : ne pas laisser une variable dans un état indéfini lorsque le langage l’autorise.
10. **Typer ou documenter la valeur** : utiliser le système de types du langage ou une documentation claire lorsque le typage est dynamique.
11. **Éviter les valeurs magiques** : extraire les valeurs métier ou techniques répétées dans des constantes nommées.
12. **Ne pas réutiliser une variable pour un autre concept** : créer une nouvelle variable lorsque le sens ou le type change.
13. **Éviter les variables globales** : passer les dépendances et les valeurs par des paramètres ou des objets explicitement définis.
14. **Vérifier la convention à chaque revue** : tout ajout ou renommage doit respecter la checklist de ce document.

## Règles de nommage

| Élément | Convention | Exemple |
| --- | --- | --- |
| Variable locale ou membre | `camelCase` | `orderTotal` |
| Constante globale ou valeur de configuration | `UPPER_SNAKE_CASE` | `MAX_RETRY_COUNT` |
| Classe, type ou interface | `PascalCase` | `RealEstateProperty` |
| Booléen | Préfixe `is`, `has`, `can` ou `should` | `isPropertyPublished` |
| Collection | Nom au pluriel | `properties` |
| Identifiant de collection | Nom explicite suffixé par `Ids` | `propertyIds` |
| Durée | Unité dans le nom | `timeoutMs` |
| Montant | Devise dans le nom | `priceEur` |

Les identifiants doivent utiliser l’alphabet latin sans accents, sans espaces et sans caractères spéciaux. Tous les noms doivent être compréhensibles par un utilisateur français ; pour les concepts métier, privilégier des termes français comme `prixEur`, `nombreBiens` ou `estDisponible`. Les abréviations sont interdites sauf si elles sont universellement comprises, comme `id` ou `URL`.

Les noms comme `data`, `value`, `temp`, `flag` ou `object` sont interdits lorsqu’ils ne précisent pas la nature de la donnée. Les noms d’une seule lettre sont réservés aux index ou compteurs de boucle à portée très limitée.

## Exemples

| À éviter | À privilégier | Raison |
| --- | --- | --- |
| `x` | `propertyCount` | Le rôle de la valeur est explicite. |
| `data` | `propertyList` | Le nom précise la donnée transportée. |
| `flag` | `isPropertyPublished` | Le nom décrit l’état représenté. |
| `user` | `users` | Le pluriel indique une collection. |
| `timeout` | `timeoutMs` | L’unité lève toute ambiguïté. |
| `price` | `priceEur` | La devise est explicite. |
| `strName` | `propertyName` | Le nom décrit le métier plutôt que le type. |
| `MAX_RETRYCOUNT` | `MAX_RETRY_COUNT` | Les mots de la constante sont séparés. |

```text
const MAX_RETRY_COUNT = 3
const TAX_RATE = 0.20

let orderTotal = 0
const isPropertyPublished = true
const propertyIds = []
const timeoutMs = 5000
const priceEur = 250000
```

## Checklist systématique

Avant de valider toute création ou modification d’une variable :

- [ ] Son rôle métier ou technique est clairement identifié.
- [ ] Son nom est compréhensible par un utilisateur français.
- [ ] Tout terme anglais utilisé est très usuel, technique et compréhensible dans son contexte.
- [ ] La correspondance de la variable est explicite entre la BDD, le DTO et le DAO.
- [ ] Le nom et l’usage de toute nouvelle variable ont été validés par l’utilisateur avant son insertion dans le code.
- [ ] Son nom est explicite et respecte la convention du tableau.
- [ ] Sa portée est aussi réduite que possible.
- [ ] Elle est immuable sauf si une réassignation est nécessaire.
- [ ] Sa valeur initiale est valide et explicite.
- [ ] Son type est défini ou clairement documenté.
- [ ] Les unités, devises et formats ambigus sont indiqués dans le nom ou le type.
- [ ] Elle ne contient pas de valeur magique qui devrait être une constante.
- [ ] Elle n’est pas réutilisée pour représenter un autre concept.
- [ ] Les tests et la documentation concernés ont été mis à jour.

Tous les points applicables doivent être validés lors de la revue de code.

## Noms validés pour la page Gestion des Locataires

Ces noms et leurs usages ont été validés par l’utilisateur avant leur insertion dans le code.

| Élément | Nom | Usage |
| --- | --- | --- |
| Page et ressources | `gestion-locataires` | Nom commun du template HTML, de la feuille CSS et du script JavaScript. |
| Route Flask | `gestionLocataires` | Fonction qui expose et rend la page de gestion des locataires. |
| Identifiant HTML | `titre-liste-locataires` | Titre de la box « Liste des locataires » et libellé de sa région. |
| Identifiant HTML | `statut-locataires` | Message de chargement, de liste vide ou d’erreur. |
| Identifiant HTML | `table-locataires` | Tableau des locataires manipulé par le script. |
| Identifiant HTML | `corps-table-locataires` | Corps du tableau dans lequel les lignes sont insérées. |
| Constante JavaScript | `locatairesTable` | Référence vers le tableau des locataires. |
| Constante JavaScript | `locatairesTableBody` | Référence vers le corps du tableau des locataires. |
| Fonction JavaScript | `chargerLocataires` | Charge les locataires via l’API et gère tous les états de la liste. |
| Fonction JavaScript | `creerCellule` | Crée une cellule de tableau contenant un texte. |
| Paramètre JavaScript | `texte` | Contenu textuel à insérer dans une cellule. |
| Variable locale JavaScript | `cellule` | Cellule de tableau en cours de création. |
| Fonction JavaScript | `creerCelluleSexe` | Crée la cellule contenant l’icône et le libellé accessible du sexe. |
| Paramètre JavaScript | `sexe` | Valeur de sexe renvoyée par l’API pour un locataire. |
| Variable locale JavaScript | `icone` | Icône Font Awesome représentant le sexe. |
| Variable locale JavaScript | `texteCache` | Libellé du sexe réservé aux lecteurs d’écran. |
| Variable locale JavaScript | `libelleSexe` | Texte accessible associé à la valeur de sexe. |
| Variable locale JavaScript | `classeIcone` | Classe Font Awesome associée à la valeur de sexe. |
| Variable locale JavaScript | `ligne` | Ligne du tableau correspondant à un locataire. |
| Test Flask | `test_gestion_locataires_page` | Vérifie la route, le contenu et les ressources de la page. |

## Noms validés pour la fiche locataire

Ces noms et leurs usages ont été validés par l’utilisateur avant leur insertion dans le code. Le nom initial `infos-locataire` a ensuite été remplacé par `Infos_Locataire` lors de l’intégration des conventions de `main`.

| Élément | Nom | Usage |
| --- | --- | --- |
| Champ métier | `dateNaissance` | Date de naissance facultative dans la BDD, le DTO, le DAO, le JSON et le formulaire ; stockée en AAAA-MM-JJ et affichée en JJ/MM/AAAA. |
| Variable Python | `colonnesLocataire` | Colonnes de la table locataire inspectées pour migrer les bases existantes. |
| Page et ressources | `infos-locataire` | Nom commun du template HTML, de la feuille CSS et du script JavaScript de la fiche. |
| Route Flask | `infosLocataire` | Fonction qui expose la fiche locataire. |
| Route API | `get_locataire` | Fonction qui renvoie un locataire par son identifiant. |
| Fonction JavaScript | `chargerInfosLocataire` | Charge et affiche les informations du locataire sélectionné. |
| Identifiant HTML | `statut-infos-locataire` | Message de chargement ou d’erreur de la fiche. |
| Identifiant HTML | `infos-locataire` | Conteneur des informations affiché après le chargement. |
| Identifiant HTML | `titre-identite-locataire` | Titre de la box Identité et libellé de sa région. |
| Identifiant HTML | `titre-contact-locataire` | Titre de la box Contact et libellé de sa région. |
| Identifiant HTML | `titre-photo-locataire` | Titre de la box Photo et libellé de sa région. |
| Identifiant HTML | `titre-location-locataire` | Titre de la box Location et libellé de sa région. |
| Identifiant HTML | `info-locataire-prenom` | Valeur du prénom dans la box Identité. |
| Identifiant HTML | `info-locataire-date-naissance` | Date de naissance formatée dans la box Identité. |
| Identifiant HTML | `IPT-locataire-date-naissance` | Champ de saisie de la date dans le formulaire d’ajout existant. |
| Attribut HTML | `data-url-infos-locataire` | URL de la fiche générée avec `url_for` et utilisée par les lignes du tableau. |
| Variable JavaScript | `infosLocataire` | Référence vers le conteneur des informations du locataire. |
| Variable JavaScript | `infoLocatairePrenom` | Référence vers la valeur du prénom. |
| Variable JavaScript | `infoLocataireDateNaissance` | Référence vers la date de naissance formatée. |
| Classe CSS | `photo-locataire` | Emplacement réservé à la future photo du locataire. |
| Test Flask | `test_locataire_get_api` | Vérifie la lecture d’un locataire par son identifiant. |
| Test Flask | `test_infos_locataire_page` | Vérifie la route, les boxes et les ressources de la fiche. |
| Test DAO | `test_migration_adds_date_naissance` | Vérifie l’ajout de la date à une base locataire existante. |

## Noms validés pour l’intégration des conventions de main

| Élément | Nom | Usage |
| --- | --- | --- |
| Page et ressources | `Gestion_Locataires` | Remplace `gestion-locataires` pour le template, la feuille CSS et le script de la liste. |
| Page et ressources | `Infos_Locataire` | Remplace `infos-locataire` pour le template, la feuille CSS et le script de la fiche. |
| Identifiant HTML | `IPT_locataire_date_naissance` | Remplace `IPT-locataire-date-naissance` dans le formulaire de `Gestion_Bien.html`. |
