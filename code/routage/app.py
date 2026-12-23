from pathlib import Path

from flask import Flask, jsonify, render_template, request

from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dto.property_dto import PropertyDTO

CODE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = CODE_DIR / "front_end"
DEFAULT_STORAGE_DIR = CODE_DIR.parent / "biens"


def create_app(storageDir: str | Path | None = None) -> Flask:
    app = Flask(
        __name__,
        template_folder=str(FRONTEND_DIR / "templates"),
        static_folder=str(FRONTEND_DIR / "static"),
        static_url_path="/static",
    )
    app.json.ensure_ascii = False
    propertyDAO = PropertyDAO(storageDir if storageDir is not None else DEFAULT_STORAGE_DIR)
    app.extensions["property_dao"] = propertyDAO

    @app.get("/")
    @app.get("/accueil.html")
    def accueil():
        return render_template("accueil.html")

    @app.get("/ajout_bien.html")
    def ajout_bien():
        return render_template("ajout_bien.html")

    @app.get("/api/properties")
    def list_properties():
        properties = propertyDAO.get_all()
        return jsonify([propertyDTO.to_dict() for propertyDTO in properties])

    @app.post("/api/properties")
    def create_property():
        propertyDTO = PropertyDTO.from_dict(request.get_json(silent=True))
        createdProperty = propertyDAO.create(propertyDTO)
        return jsonify(createdProperty.to_dict()), 201

    @app.get("/api/properties/<propertyId>")
    def get_property(propertyId: str):
        propertyDTO = propertyDAO.get_by_id(propertyId)
        return jsonify(propertyDTO.to_dict())

    @app.put("/api/properties/<propertyId>")
    def update_property(propertyId: str):
        propertyDTO = PropertyDTO.from_dict(request.get_json(silent=True))
        updatedProperty = propertyDAO.update(propertyId, propertyDTO)
        return jsonify(updatedProperty.to_dict())

    @app.delete("/api/properties/<propertyId>")
    def delete_property(propertyId: str):
        propertyDAO.delete(propertyId)
        return "", 204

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
