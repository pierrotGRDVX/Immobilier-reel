from flask import Blueprint, current_app, jsonify

proprioBlueprint = Blueprint("proprio", __name__)


@proprioBlueprint.get("/api/proprios")
def list_proprios():
    proprioDAO = current_app.extensions["proprio_dao"]
    proprios = proprioDAO.getAll()
    return jsonify([proprioDTO.to_dict() for proprioDTO in proprios])
