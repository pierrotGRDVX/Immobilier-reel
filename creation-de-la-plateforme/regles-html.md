# Règles de création des pages HTML

## Objectif et portée

Ce document définit les règles obligatoires de création et de modification des pages HTML de la plateforme. Il s’applique aux templates Jinja de `code/front_end/templates/`, à leurs feuilles de style et scripts associés, ainsi qu’aux routes Flask et aux tests qui les exposent.

La convention de `variables.md` reste applicable à toutes les variables, fonctions, classes et constantes introduites par une page. Le nom et l’usage de chaque nouvelle variable doivent notamment être validés par l’utilisateur avant son insertion dans le code.

## Règles générales de formatage et de nommage

1. **Utiliser Bulma pour formater les pages** : la plateforme utilise Bulma comme bibliothèque de référence pour la mise en forme. Les classes et les composants Bulma doivent être privilégiés ; les styles personnalisés sont réservés aux besoins qu’ils ne couvrent pas.
2. **Ne nommer que les éléments dont l’identification est nécessaire** : ne pas attribuer d’`id` ou de nom personnalisé à un élément si son identification n’est pas nécessaire. Un `id` est notamment justifié lorsqu’il est requis par un `label`, un script, une ancre ou un test ; les classes Bulma requises pour le formatage ne sont pas concernées.
3. **Utiliser des noms compréhensibles par un utilisateur français** : les identifiants, les classes personnalisées et les variables doivent employer des termes français ou des termes techniques usuels immédiatement compréhensibles, en respectant `variables.md`.
4. **Préfixer les identifiants des éléments utilisés par les scripts selon leur type** : les `box` Bulma doivent commencer par `box`, les `input` par `IPT`, les `select` par `SLT`, les `textarea` par `TXT` et les boutons radio (`input type="radio"`) par `RDO`. Le reste de l’identifiant doit respecter les règles de nécessité et de compréhensibilité définies ci-dessus.
5. **Identifier les titres de box pour leur formatage CSS** : lorsqu’une `box` Bulma contient un titre décrivant son contenu, ce titre doit être nommé « titre box » et porter la classe `titre-box`, afin que le CSS associé puisse lui appliquer un formatage spécial.
6. **Structurer chaque page en trois éléments** :
   - **En-tête** : il est constitué par le template `Base.html` ;
   - **Contenu central** : l’élément central est désigné par « contenu central » et porte la classe `contenu-central` ;
   - **Barre latérale** : l’élément latéral est désigné par « barre latérale » et porte la classe `barre-laterale`.

## Emplacement et nommage

| Élément | Emplacement | Règle |
| --- | --- | --- |
| Template de page | `code/front_end/templates/<nom>.html` | Porter un nom court, explicite et unique. |
| Style propre à la page | `code/front_end/static/css/<nom>.css` | Reprendre exactement le nom du template. |
| Script propre à la page | `code/front_end/static/js/<nom>.js` | Reprendre exactement le nom du template. |
| Route Flask | `code/routage/app.py` | Exposer le template avec `render_template`. |
| Tests de la page | `code/tests/` | Couvrir la route, le contenu et les ressources associés. |

Le nom `<nom>` des fichiers HTML et JavaScript doit commencer chaque mot par une majuscule. Lorsque le nom comporte plusieurs mots, ceux-ci doivent être séparés par un underscore (`_`), par exemple `Detail_Bien.html` et `Detail_Bien.js`. Un mot peut être raccourci si son sens reste clair, par exemple `Gest_Bien.html` et `Gest_Bien.js` pour « Gestion Bien ». Les noms restent sans accents, sans espaces ni caractères spéciaux autres que `_`.

Le nom de chaque fichier HTML ou JavaScript doit être proposé à l’utilisateur avant sa création. La feuille de style associée reprend exactement le même nom que le template.

Chaque page doit être associée à un script portant exactement le même nom, conformément au `README.md`. Une feuille de style portant le même nom est requise lorsque la page possède des styles spécifiques. Le template `Base.html` est un template commun, pas une page autonome : il ne doit ni avoir de route propre ni être soumis à cette association de fichiers.

## Route et rendu Flask

1. **Déclarer une route explicite** : chaque page accessible doit posséder une route Flask dans `code/routage/app.py` et être rendue avec `render_template("<nom>.html")`.
2. **Nommer la fonction de route selon son rôle** : son nom doit identifier la page ou l’action rendue et respecter `variables.md`.
3. **Utiliser `url_for` pour les liens internes** : les liens vers les routes doivent utiliser le nom de la fonction Flask plutôt qu’une URL écrite en dur.
4. **Utiliser `url_for` pour les ressources statiques** : les chemins CSS, JavaScript et images doivent être générés avec `url_for('static', filename='...')`.
5. **Séparer les responsabilités** : la route prépare et rend la page ; les règles métier restent dans les DTO, DAO ou services concernés et ne sont pas dupliquées dans le template.

## Utilisation du template commun

Toute nouvelle page ou page refondue doit hériter de `code/front_end/templates/Base.html` avec `{% extends "Base.html" %}`.

- Le bloc `title` définit le titre propre à la page.
- Le bloc `styles` contient les liens vers ses feuilles de style.
- Le bloc `content` contient son contenu principal.
- Le bloc `scripts` contient ses scripts.

Le template enfant ne doit pas dupliquer le `<!doctype html>`, l’élément `<html>`, le `<head>`, l’en-tête ou la navigation fournis par `Base.html`. Il définit le contenu central et la barre latérale sans dupliquer la structure commune. Une modification du template commun doit être revue pour toutes les pages qui en héritent.

## Structure HTML et contenu

1. **Conserver un document français valide** : `Base.html` doit conserver `<!doctype html>`, `<html lang="fr">`, l’encodage `utf-8` et la balise `viewport` adaptée aux écrans mobiles.
2. **Donner un titre unique et explicite** : chaque page doit avoir un `<title>` distinct, de préférence sous la forme `Nom de la page | Immobilier-reel`.
3. **Utiliser une hiérarchie de titres cohérente** : la page doit contenir un seul `<h1>` principal ; les `<h2>`, `<h3>` et niveaux suivants doivent décrire les sections sans sauter de niveau pour obtenir un effet visuel.
4. **Privilégier les éléments sémantiques** : utiliser `header`, `nav`, `main`, `section`, `article`, `form` ou `footer` selon leur rôle au lieu de remplacer systématiquement ces éléments par des `div`.
5. **Nommer les régions principales** : une `section` doit avoir un titre ; lorsque nécessaire, le lier avec `aria-labelledby`. La navigation principale doit conserver un libellé accessible.
6. **Rédiger les textes visibles en français** : utiliser des libellés compréhensibles, cohérents avec le vocabulaire métier et sans jargon inutile. Les accents doivent être enregistrés directement en UTF-8.
7. **Séparer structure, présentation et comportement** : ne pas utiliser de balises ou d’attributs HTML uniquement pour obtenir un style, et ne pas placer de styles ou de scripts incorporés dans le template.

## Feuilles de style et scripts

- Charger le CSS dans le bloc `styles` et le JavaScript dans le bloc `scripts` avec `url_for`.
- Charger le script avec `defer` lorsque son exécution doit attendre l’analyse du document.
- Regrouper les styles réellement communs dans une ressource partagée plutôt que les copier dans chaque page.
- Limiter les sélecteurs propres à une page à son périmètre afin d’éviter de modifier involontairement les autres pages.
- Prévoir les états `hover`, `focus`, `focus-visible` et `disabled` lorsqu’ils s’appliquent aux composants interactifs.
- Vérifier le rendu sur mobile et sur ordinateur, sans largeur fixe provoquant un défilement horizontal.
- Ne pas ajouter d’autre bibliothèque, framework ou ressource externe que Bulma sans validation préalable.

## Formulaires et échanges avec l’API

1. **Associer chaque champ à son label** : chaque `input`, `select` ou `textarea` doit avoir un `label` dont l’attribut `for` correspond exactement à son `id`.
2. **Aligner les noms des champs sur le contrat de données** : les attributs `name`, les clés JSON, le DTO et le DAO doivent utiliser une correspondance explicite et respecter `variables.md`.
3. **Choisir le type de champ approprié** : utiliser notamment `number`, `email`, `date` ou `textarea` selon la donnée attendue.
4. **Reproduire les contraintes métier dans le formulaire** : `required`, `min`, `max`, `step`, `maxlength`, `inputmode` et `autocomplete` doivent être renseignés lorsque pertinent. Ces contrôles ne remplacent jamais la validation côté serveur.
5. **Typer explicitement les boutons** : utiliser `type="submit"` pour l’envoi et `type="button"` pour une action JavaScript afin d’éviter une soumission accidentelle.
6. **Annoncer les états dynamiques** : les messages de chargement, de succès et d’erreur doivent utiliser une région `role="status"` avec `aria-live="polite"`, ou `role="alert"` pour une erreur urgente.
7. **Rendre les erreurs compréhensibles** : identifier le champ concerné, décrire la correction attendue et ne pas communiquer l’erreur uniquement par une couleur.
8. **Prévoir l’absence de JavaScript** : ajouter un message `<noscript>` lorsque le contenu ou le service dépend entièrement de JavaScript.
9. **Gérer tous les états de la requête** : l’interface doit traiter le chargement, le succès, une liste vide, une erreur réseau et une erreur renvoyée par l’API ; un bouton de soumission doit être désactivé pendant un envoi afin d’éviter les doublons.

## Accessibilité et sécurité

- Tous les contenus et actions doivent être utilisables au clavier, avec un focus visible et un ordre de tabulation logique.
- Les images informatives doivent avoir un attribut `alt` pertinent ; les images décoratives doivent avoir `alt=""`.
- Les contrastes, la taille des textes et les zones cliquables doivent rester lisibles et utilisables, y compris lors d’un zoom.
- N’utiliser ARIA que pour compléter une sémantique absente ou insuffisante ; ne pas détourner une balise native au profit d’attributs ARIA.
- Échapper les données fournies par les utilisateurs. Ne pas utiliser le filtre Jinja `safe` sur une donnée non fiable.
- Insérer les données issues de l’API avec `textContent` ou des méthodes DOM sûres plutôt qu’avec `innerHTML`.
- Ne jamais intégrer de secret, de jeton ou de donnée confidentielle dans le HTML, le CSS ou le JavaScript côté client.

## Vérifications obligatoires

Avant de valider une création ou une modification de page :

1. Ouvrir chaque route concernée et vérifier une réponse HTTP 200 ainsi que le rendu attendu.
2. Vérifier que les URL des ressources statiques sont générées correctement et que chaque ressource répond avec un statut 200.
3. Contrôler les titres, la hiérarchie, les labels, les identifiants, les liens et les états des formulaires.
4. Tester les parcours au clavier, l’affichage mobile, l’affichage ordinateur et les messages d’erreur.
5. Ajouter ou adapter les tests Flask et JavaScript nécessaires dans `code/tests/`.
6. Exécuter depuis la racine du projet :

```bash
python3 -m unittest discover -s code/tests -t code -v
```

## Checklist systématique

- [ ] Bulma est utilisé en priorité pour le formatage et les styles personnalisés sont justifiés.
- [ ] Aucun identifiant ou nom personnalisé n’est ajouté sans nécessité d’identification.
- [ ] Tous les noms choisis sont compréhensibles par un utilisateur français.
- [ ] Les identifiants des éléments utilisés par les scripts commencent par `box`, `IPT`, `SLT`, `TXT` ou `RDO` selon leur type.
- [ ] Tout titre décrivant le contenu d’une box porte la classe `titre-box` pour son formatage CSS spécifique.
- [ ] Chaque page comporte l’en-tête de `Base.html`, le contenu central `contenu-central` et la barre latérale `barre-laterale`.
- [ ] Le template, le script et les styles respectent les emplacements et les règles de nommage.
- [ ] Toute nouvelle variable a été validée et respecte `variables.md`.
- [ ] La route Flask rend le bon template et les liens internes utilisent `url_for`.
- [ ] La page hérite de `Base.html` sans dupliquer sa structure commune.
- [ ] Le titre, le `<h1>`, les sections et les textes français sont explicites.
- [ ] Le HTML est sémantique et ne contient ni style ni script incorporé.
- [ ] Les ressources CSS et JavaScript sont chargées au bon endroit avec `url_for`.
- [ ] Chaque champ possède un label associé et des contraintes cohérentes avec le serveur.
- [ ] Les états de chargement, de succès, de vide et d’erreur sont traités.
- [ ] La navigation au clavier, les focus, les contrastes et les alternatives textuelles sont vérifiés.
- [ ] Le rendu mobile et ordinateur ne présente pas de débordement horizontal.
- [ ] Les données non fiables sont échappées et aucun secret n’est exposé.
- [ ] Les tests concernés ont été ajoutés ou mis à jour et passent.

Tous les points applicables doivent être validés lors de la revue de code.
