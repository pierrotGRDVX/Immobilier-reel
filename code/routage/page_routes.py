from flask import Blueprint, render_template

pageBlueprint = Blueprint("page", __name__)


@pageBlueprint.get("/")
@pageBlueprint.get("/accueil.html")
def accueil():
    return render_template("accueil.html")


@pageBlueprint.get("/ajout_bien.html")
def ajout_bien():
    return render_template("ajout_bien.html")


@pageBlueprint.get("/proprietaires.html")
def proprietaires():
    return render_template("proprietaires.html")
