# Règles JavaScript

## Objectif et portée

Ce document définit les règles obligatoires de création et d’organisation des fichiers JavaScript du projet. Il s’applique à chaque fichier JavaScript ajouté ou modifié dans `code/front_end/static/js/`.

## Règles de création

1. **Classer les éléments de code suivant leurs fonctions** : chaque fichier JavaScript doit être organisé en sections distinctes selon le rôle de son code. Chaque section doit être indiquée par un commentaire placé immédiatement avant son contenu.

   Les commentaires doivent respecter exactement les intitulés et l’ordre suivants :

   1. `// élément de téléchargement des données`
   2. `// mise en forme de la page`
   3. `// création des lecteurs de la page`
   4. `// envoi des données`
   5. `// fonction de la page JavaScript`

   Cette organisation doit permettre d’identifier rapidement la fonction de chaque partie du fichier et de retrouver les éléments de code au même emplacement d’un script à l’autre.
