from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.locataire_dto import LocataireDTO

locataireBlueprint = Blueprint("locataire", __name__)


@locataireBlueprint.post("/api/locataires")
def create_locataire():
    locataireDAO = current_app.extensions["locataire_dao"]
    locataireDTO = LocataireDTO.from_dict(request.get_json(silent=True))
    locataireCree = locataireDAO.create(locataireDTO)
    return jsonify(locataireCree.to_dict()), 201


@locataireBlueprint.get("/api/locataires")
def list_locataires():
    locataireDAO = current_app.extensions["locataire_dao"]
    locataires = locataireDAO.getAll()
    return jsonify([locataireDTO.to_dict() for locataireDTO in locataires])
