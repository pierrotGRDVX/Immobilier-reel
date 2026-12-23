from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.property_dto import PropertyDTO

bienBlueprint = Blueprint("bien", __name__)


def _validerLocataire(propertyDTO: PropertyDTO) -> None:
    if propertyDTO.locataireId is None:
        return
    locataireDAO = current_app.extensions["locataire_dao"]
    try:
        locataireDAO.get_by_id(propertyDTO.locataireId)
    except KeyError as error:
        raise ValueError("Le locataire sélectionné est introuvable.") from error


@bienBlueprint.get("/api/types-bien")
def list_types_bien():
    typeBienDAO = current_app.extensions["type_bien_dao"]
    typesBien = typeBienDAO.getAll()
    return jsonify([typeBienDTO.to_dict() for typeBienDTO in typesBien])


@bienBlueprint.get("/api/types-utilisation")
def list_types_utilisation():
    typeUtilisationDAO = current_app.extensions["type_utilisation_dao"]
    typesUtilisation = typeUtilisationDAO.getAll()
    return jsonify([typeUtilisationDTO.to_dict() for typeUtilisationDTO in typesUtilisation])


@bienBlueprint.get("/api/etats-bien")
def list_etats_bien():
    etatBienDAO = current_app.extensions["etat_bien_dao"]
    etatsBien = etatBienDAO.getAll()
    return jsonify([etatBienDTO.to_dict() for etatBienDTO in etatsBien])


@bienBlueprint.get("/api/properties")
def list_properties():
    propertyDAO = current_app.extensions["property_dao"]
    properties = propertyDAO.get_all()
    return jsonify([propertyDTO.to_dict() for propertyDTO in properties])


@bienBlueprint.post("/api/properties")
def create_property():
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = PropertyDTO.from_dict(request.get_json(silent=True))
    _validerLocataire(propertyDTO)
    createdProperty = propertyDAO.create(propertyDTO)
    return jsonify(createdProperty.to_dict()), 201


@bienBlueprint.get("/api/properties/<propertyId>")
def get_property(propertyId: str):
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = propertyDAO.get_by_id(propertyId)
    return jsonify(propertyDTO.to_dict())


@bienBlueprint.put("/api/properties/<propertyId>")
def update_property(propertyId: str):
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = PropertyDTO.from_dict(request.get_json(silent=True))
    _validerLocataire(propertyDTO)
    updatedProperty = propertyDAO.update(propertyId, propertyDTO)
    return jsonify(updatedProperty.to_dict())


@bienBlueprint.delete("/api/properties/<propertyId>")
def delete_property(propertyId: str):
    propertyDAO = current_app.extensions["property_dao"]
    propertyDAO.delete(propertyId)
    return "", 204
