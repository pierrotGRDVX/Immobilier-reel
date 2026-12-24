from flask import Blueprint, current_app, render_template, request

pageBlueprint = Blueprint("page", __name__)


@pageBlueprint.get("/")
@pageBlueprint.get("/accueil.html")
def accueil():
    return render_template(
        "Accueil.html",
        pageTitle="Accueil",
        pageSubtitle="Consultez les biens enregistrés et ajoutez un nouveau bien à la plateforme.",
    )


@pageBlueprint.get("/gestionbien.html")
def gestionbien():
    return render_template(
        "Gestion_Bien.html",
        pageTitle="Gestion des biens",
        pageSubtitle="Consultez et gérez les biens de la plateforme.",
    )


@pageBlueprint.get("/gestion-locataires.html")
def gestionLocataires():
    return render_template(
        "Gestion_Locataires.html",
        pageTitle="Gestion des Locataires",
        pageSubtitle="Consultez la liste des locataires de la plateforme.",
    )


@pageBlueprint.get("/infos-locataire.html")
def infosLocataire():
    return render_template(
        "Infos_Locataire.html",
        pageTitle="Informations du locataire",
        pageSubtitle="Consultez les informations personnelles et les locations du locataire.",
    )


@pageBlueprint.get("/infobien.html")
def infobien():
    propertyId = request.args.get("id")
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = propertyDAO.get_by_id(propertyId)
    return render_template(
        "Info_Bien.html",
        pageTitle=propertyDTO.address,
        pageSubtitle=_extraireRue(propertyDTO.address),
    )


@pageBlueprint.get("/ajouterbien.html")
def ajouterbien():
    return render_template(
        "Ajouter_Bien.html",
        pageTitle="Ajouter bien",
        pageSubtitle="Renseignez les informations du bien à ajouter à la plateforme.",
    )


@pageBlueprint.get("/nouvelleintervention.html")
def nouvelleintervention():
    return render_template(
        "Nouvelle_Intervention.html",
        pageTitle="Nouvelle Intervention",
        pageSubtitle="Sélectionnez le bien concerné et le type d’intervention effectuée.",
    )


@pageBlueprint.get("/proprio.html")
def proprio():
    return render_template(
        "Proprietaire.html",
        pageTitle="Propriétaires",
        pageSubtitle="Cette page permettra de gérer les propriétaires de la plateforme.",
    )


def _extraireRue(adresse: str) -> str:
    return adresse.split(",")[0].strip()
