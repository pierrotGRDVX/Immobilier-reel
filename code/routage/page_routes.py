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


@pageBlueprint.get("/bien.html")
def bien():
    return render_template(
        "bien.html",
        pageTitle="Bien",
        pageSubtitle="Gérez les biens de la plateforme.",
    )


@pageBlueprint.get("/ajouterbien.html")
def ajouterbien():
    return render_template(
        "ajouterbien.html",
        pageTitle="Ajouter bien",
        pageSubtitle="Renseignez les informations du bien à ajouter à la plateforme.",
    )


@pageBlueprint.get("/proprio.html")
def proprio():
    return render_template(
        "proprio.html",
        pageTitle="Propriétaires",
        pageSubtitle="Cette page permettra de gérer les propriétaires de la plateforme.",
    )
