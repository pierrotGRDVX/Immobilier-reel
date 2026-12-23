from collections.abc import Mapping
from typing import Any

from flask import Blueprint, current_app, jsonify, request

from base_de_donnees.dto.affectation_gestionnaire_dto import AffectationGestionnaireDTO
from base_de_donnees.dto.affectation_locataire_dto import AffectationLocataireDTO
from base_de_donnees.dto.intervention_dto import InterventionDTO

historiqueBlueprint = Blueprint("historique", __name__)


def _ensure_property(propertyId: str) -> None:
    current_app.extensions["property_dao"].get_by_id(propertyId)


def _request_data(propertyId: str) -> dict[str, Any]:
    data = request.get_json(silent=True)
    if not isinstance(data, Mapping):
        raise ValueError("Le corps de la requête doit être un objet JSON.")
    return {**data, "bienId": propertyId}


@historiqueBlueprint.get("/api/properties/<propertyId>/interventions")
def list_interventions(propertyId: str):
    _ensure_property(propertyId)
    interventions = current_app.extensions["intervention_dao"].get_all(propertyId)
    return jsonify([intervention.to_dict() for intervention in interventions])


@historiqueBlueprint.post("/api/properties/<propertyId>/interventions")
def create_intervention(propertyId: str):
    _ensure_property(propertyId)
    interventionDTO = InterventionDTO.from_dict(_request_data(propertyId))
    createdIntervention = current_app.extensions["intervention_dao"].create(
        interventionDTO
    )
    return jsonify(createdIntervention.to_dict()), 201


@historiqueBlueprint.get("/api/properties/<propertyId>/affectations-locataires")
def list_affectations_locataires(propertyId: str):
    _ensure_property(propertyId)
    affectations = current_app.extensions["affectation_locataire_dao"].get_all(
        propertyId
    )
    return jsonify([affectation.to_dict() for affectation in affectations])


@historiqueBlueprint.post("/api/properties/<propertyId>/affectations-locataires")
def create_affectation_locataire(propertyId: str):
    _ensure_property(propertyId)
    affectationDTO = AffectationLocataireDTO.from_dict(_request_data(propertyId))
    createdAffectation = current_app.extensions["affectation_locataire_dao"].assign(
        affectationDTO
    )
    return jsonify(createdAffectation.to_dict()), 201


@historiqueBlueprint.get("/api/properties/<propertyId>/affectations-gestionnaires")
def list_affectations_gestionnaires(propertyId: str):
    _ensure_property(propertyId)
    affectations = current_app.extensions["affectation_gestionnaire_dao"].get_all(
        propertyId
    )
    return jsonify([affectation.to_dict() for affectation in affectations])


@historiqueBlueprint.post("/api/properties/<propertyId>/affectations-gestionnaires")
def create_affectation_gestionnaire(propertyId: str):
    _ensure_property(propertyId)
    affectationDTO = AffectationGestionnaireDTO.from_dict(_request_data(propertyId))
    createdAffectation = current_app.extensions[
        "affectation_gestionnaire_dao"
    ].assign(affectationDTO)
    return jsonify(createdAffectation.to_dict()), 201
