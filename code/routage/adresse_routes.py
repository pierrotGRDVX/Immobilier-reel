from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.adresse_dto import AdresseDTO

adresseBlueprint = Blueprint("adresse", __name__)


@adresseBlueprint.get("/api/villes")
def list_villes():
    villeDAO = current_app.extensions["ville_dao"]
    villes = villeDAO.getAll()
    return jsonify([villeDTO.to_dict() for villeDTO in villes])


@adresseBlueprint.get("/api/adresses")
def list_adresses():
    adresseDAO = current_app.extensions["adresse_dao"]
    adresses = adresseDAO.getAllFormatees()
    return jsonify([adresseDTO.to_dict() for adresseDTO in adresses])


@adresseBlueprint.post("/api/adresses")
def create_adresse():
    adresseDAO = current_app.extensions["adresse_dao"]
    adresseDTO = AdresseDTO.from_dict(request.get_json(silent=True))
    adresseCreee = adresseDAO.create(adresseDTO)
    return jsonify(adresseCreee.to_dict()), 201
