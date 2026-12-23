from collections.abc import Mapping
from typing import Any

from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.property_dto import PropertyDTO

bienBlueprint = Blueprint("bien", __name__)


def _serialized_property(
    propertyDTO: PropertyDTO,
    locataireId: int | None,
    gestionnaireBienId: int | None,
) -> dict[str, Any]:
    data = propertyDTO.to_dict()
    data["locataireId"] = locataireId
    data["gestionnaireBienId"] = gestionnaireBienId
    return data


def _property_dict(propertyDTO: PropertyDTO) -> dict[str, Any]:
    locataire = current_app.extensions["affectation_locataire_dao"].get_current(
        propertyDTO.id
    )
    gestionnaire = current_app.extensions["affectation_gestionnaire_dao"].get_current(
        propertyDTO.id
    )
    return _serialized_property(
        propertyDTO,
        locataire.locataireId if locataire is not None else None,
        gestionnaire.gestionnaireId if gestionnaire is not None else None,
    )


def _property_list_dict(properties: list[PropertyDTO]) -> list[dict[str, Any]]:
    locataireIds = current_app.extensions["affectation_locataire_dao"].get_current_ids()
    gestionnaireIds = current_app.extensions[
        "affectation_gestionnaire_dao"
    ].get_current_ids()
    return [
        _serialized_property(
            propertyDTO,
            locataireIds.get(propertyDTO.id),
            gestionnaireIds.get(propertyDTO.id),
        )
        for propertyDTO in properties
    ]


def _reject_legacy_assignment(data: Any) -> None:
    if not isinstance(data, Mapping):
        return
    if "locataireId" in data:
        raise ValueError(
            "Utilisez POST /api/properties/<id>/affectations-locataires "
            "pour changer de locataire."
        )
    if "gestionnaireBienId" in data or "gestionnaireId" in data:
        raise ValueError(
            "Utilisez POST /api/properties/<id>/affectations-gestionnaires "
            "pour changer de gestionnaire."
        )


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


@bienBlueprint.get("/api/types-intervention")
def list_types_intervention():
    typeInterventionDAO = current_app.extensions["type_intervention_dao"]
    typesIntervention = typeInterventionDAO.getAll()
    return jsonify([typeInterventionDTO.to_dict() for typeInterventionDTO in typesIntervention])


@bienBlueprint.get("/api/etats-bien")
def list_etats_bien():
    etatBienDAO = current_app.extensions["etat_bien_dao"]
    etatsBien = etatBienDAO.getAll()
    return jsonify([etatBienDTO.to_dict() for etatBienDTO in etatsBien])


@bienBlueprint.get("/api/properties")
def list_properties():
    propertyDAO = current_app.extensions["property_dao"]
    properties = propertyDAO.get_all()
    return jsonify(_property_list_dict(properties))


@bienBlueprint.post("/api/properties")
def create_property():
    data = request.get_json(silent=True)
    _reject_legacy_assignment(data)
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = PropertyDTO.from_dict(data)
    createdProperty = propertyDAO.create(propertyDTO)
    return jsonify(_property_dict(createdProperty)), 201


@bienBlueprint.get("/api/properties/<propertyId>")
def get_property(propertyId: str):
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = propertyDAO.get_by_id(propertyId)
    return jsonify(_property_dict(propertyDTO))


@bienBlueprint.put("/api/properties/<propertyId>")
def update_property(propertyId: str):
    data = request.get_json(silent=True)
    _reject_legacy_assignment(data)
    propertyDAO = current_app.extensions["property_dao"]
    propertyDTO = PropertyDTO.from_dict(data)
    updatedProperty = propertyDAO.update(propertyId, propertyDTO)
    return jsonify(_property_dict(updatedProperty))


@bienBlueprint.delete("/api/properties/<propertyId>")
def delete_property(propertyId: str):
    propertyDAO = current_app.extensions["property_dao"]
    propertyDAO.delete(propertyId)
    return "", 204
