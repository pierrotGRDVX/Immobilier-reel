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

## Champs du formulaire d’adresse

Le template réutilisable `code/front_end/templates/templates situationel/popup-adresse.html` utilise les champs suivants :

| Nom du champ | Identifiant HTML | Usage |
| --- | --- | --- |
| `numeroRue` | `IPTNumeroRue` | Numéro de rue facultatif, pouvant contenir une mention comme « bis ». |
| `nomRue` | `IPTNomRue` | Nom de la rue obligatoire. |
| `codePostal` | `IPTCodePostal` | Code postal obligatoire de cinq chiffres, saisi comme texte pour conserver les zéros initiaux. |
| `ville` | `IPTVille` | Nom de la ville obligatoire. |
| `complementAdresse1` | `IPTComplementAdresse1` | Premier complément d’adresse facultatif, par exemple une résidence. |
| `complementAdresse2` | `IPTComplementAdresse2` | Deuxième complément d’adresse facultatif, par exemple un bâtiment et un appartement. |
| `complementAdresse3` | `IPTComplementAdresse3` | Troisième complément d’adresse facultatif pour toute autre précision. |

La correspondance de ces champs avec l’API et la base de données sera définie lors de l’implémentation de leur enregistrement.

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
