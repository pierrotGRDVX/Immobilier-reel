from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.assurance_dto import AssuranceDTO

assuranceBlueprint = Blueprint("assurance", __name__)


@assuranceBlueprint.post("/api/assurances")
def create_assurance():
    assuranceDAO = current_app.extensions["assurance_dao"]
    assuranceDTO = AssuranceDTO.from_dict(request.get_json(silent=True))
    assuranceCreee = assuranceDAO.create(assuranceDTO)
    return jsonify(assuranceCreee.to_dict()), 201
