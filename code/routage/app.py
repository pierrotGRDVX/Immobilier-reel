from pathlib import Path

from flask import Flask, jsonify

from base_de_donnees.dao.adresse_dao import AdresseDAO
from base_de_donnees.dao.affectation_gestionnaire_dao import AffectationGestionnaireDAO
from base_de_donnees.dao.affectation_locataire_dao import AffectationLocataireDAO
from base_de_donnees.dao.assurance_dao import AssuranceDAO
from base_de_donnees.dao.etat_bien_dao import EtatBienDAO
from base_de_donnees.dao.gestionnaire_bien_dao import GestionnaireBienDAO
from base_de_donnees.dao.intervention_dao import InterventionDAO
from base_de_donnees.dao.locataire_dao import LocataireDAO
from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dao.proprio_dao import ProprioDAO
from base_de_donnees.dao.type_bien_dao import TypeBienDAO
from base_de_donnees.dao.type_intervention_dao import TypeInterventionDAO
from base_de_donnees.dao.type_utilisation_dao import TypeUtilisationDAO
from base_de_donnees.dao.ville_dao import VilleDAO
from routage.adresse_routes import adresseBlueprint
from routage.assurance_routes import assuranceBlueprint
from routage.bien_routes import bienBlueprint
from routage.gestionnaire_routes import gestionnaireBlueprint
from routage.historique_routes import historiqueBlueprint
from routage.locataire_routes import locataireBlueprint
from routage.page_routes import pageBlueprint
from routage.proprio_routes import proprioBlueprint

CODE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = CODE_DIR / "front_end"
DEFAULT_STORAGE_DIR = CODE_DIR.parent / "biens"


def create_app(
    storageDir: str | Path | None = None,
    cheminBase: str | Path | None = None,
) -> Flask:
    app = Flask(
        __name__,
        template_folder=str(FRONTEND_DIR / "templates"),
        static_folder=str(FRONTEND_DIR / "static"),
        static_url_path="/static",
    )
    app.json.ensure_ascii = False
    cheminBaseDefaut = CODE_DIR / "base_de_donnees" / "bdd_imo.db"
    cheminBaseEffectif = cheminBase if cheminBase is not None else cheminBaseDefaut
    propertyDAO = PropertyDAO(
        cheminBaseEffectif,
        storageDir if storageDir is not None else DEFAULT_STORAGE_DIR,
    )
    villeDAO = VilleDAO(cheminBaseEffectif)
    adresseDAO = AdresseDAO(cheminBaseEffectif)
    typeBienDAO = TypeBienDAO(cheminBaseEffectif)
    typeInterventionDAO = TypeInterventionDAO(cheminBaseEffectif)
    typeUtilisationDAO = TypeUtilisationDAO(cheminBaseEffectif)
    etatBienDAO = EtatBienDAO(cheminBaseEffectif)
    proprioDAO = ProprioDAO(cheminBaseEffectif)
    assuranceDAO = AssuranceDAO(cheminBaseEffectif)
    locataireDAO = LocataireDAO(cheminBaseEffectif)
    gestionnaireBienDAO = GestionnaireBienDAO(cheminBaseEffectif)
    interventionDAO = InterventionDAO(cheminBaseEffectif)
    affectationLocataireDAO = AffectationLocataireDAO(cheminBaseEffectif)
    affectationGestionnaireDAO = AffectationGestionnaireDAO(cheminBaseEffectif)
    app.extensions["property_dao"] = propertyDAO
    app.extensions["ville_dao"] = villeDAO
    app.extensions["adresse_dao"] = adresseDAO
    app.extensions["type_bien_dao"] = typeBienDAO
    app.extensions["type_intervention_dao"] = typeInterventionDAO
    app.extensions["type_utilisation_dao"] = typeUtilisationDAO
    app.extensions["etat_bien_dao"] = etatBienDAO
    app.extensions["proprio_dao"] = proprioDAO
    app.extensions["assurance_dao"] = assuranceDAO
    app.extensions["locataire_dao"] = locataireDAO
    app.extensions["gestionnaire_bien_dao"] = gestionnaireBienDAO
    app.extensions["intervention_dao"] = interventionDAO
    app.extensions["affectation_locataire_dao"] = affectationLocataireDAO
    app.extensions["affectation_gestionnaire_dao"] = affectationGestionnaireDAO

    app.register_blueprint(pageBlueprint)
    app.register_blueprint(proprioBlueprint)
    app.register_blueprint(bienBlueprint)
    app.register_blueprint(adresseBlueprint)
    app.register_blueprint(assuranceBlueprint)
    app.register_blueprint(locataireBlueprint)
    app.register_blueprint(gestionnaireBlueprint)
    app.register_blueprint(historiqueBlueprint)

    @app.errorhandler(ValueError)
    def handle_value_error(error: ValueError):
        return jsonify({"error": str(error)}), 400

    @app.errorhandler(KeyError)
    def handle_key_error(error: KeyError):
        return jsonify({"error": "Bien introuvable."}), 404

    return app


def main() -> None:
    app = create_app()
    app.run(host="127.0.0.1", port=5000)


if __name__ == "__main__":
    main()
