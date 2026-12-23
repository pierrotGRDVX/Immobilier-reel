from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.gestionnaire_bien_dto import GestionnaireBienDTO

gestionnaireBlueprint = Blueprint("gestionnaire", __name__)


@gestionnaireBlueprint.post("/api/gestionnaires-bien")
def create_gestionnaire_bien():
    gestionnaireBienDAO = current_app.extensions["gestionnaire_bien_dao"]
    gestionnaireBienDTO = GestionnaireBienDTO.from_dict(request.get_json(silent=True))
    gestionnaireBienCree = gestionnaireBienDAO.create(gestionnaireBienDTO)
    return jsonify(gestionnaireBienCree.to_dict()), 201


@gestionnaireBlueprint.get("/api/gestionnaires-bien")
def list_gestionnaires_bien():
    gestionnaireBienDAO = current_app.extensions["gestionnaire_bien_dao"]
    gestionnairesBien = gestionnaireBienDAO.getAll()
    return jsonify([gestionnaireBienDTO.to_dict() for gestionnaireBienDTO in gestionnairesBien])
