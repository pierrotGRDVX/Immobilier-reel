from flask import Blueprint, render_template

pageBlueprint = Blueprint("page", __name__)


@pageBlueprint.get("/")
@pageBlueprint.get("/accueil.html")
def accueil():
    return render_template(
        "accueil.html",
        pageTitle="Accueil",
        pageSubtitle="Consultez les biens enregistrés et ajoutez un nouveau bien à la plateforme.",
    )


@pageBlueprint.get("/ajout_bien.html")
def ajout_bien():
    return render_template(
        "ajout_bien.html",
        pageTitle="Ajout bien",
        pageSubtitle="Renseignez les informations du bien à ajouter à la plateforme.",
    )


@pageBlueprint.get("/proprietaires.html")
def proprietaires():
    return render_template(
        "proprietaires.html",
        pageTitle="Propriétaires",
        pageSubtitle="Cette page permettra de gérer les propriétaires de la plateforme.",
    )
