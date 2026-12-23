import json
import re
import sqlite3
from dataclasses import replace
from datetime import date
from pathlib import Path
from uuid import uuid4

from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.property_dto import PropertyDTO

PROPERTY_FILE_NAME = "property.json"
PROPERTY_ID_PATTERN = re.compile(r"^[0-9a-f]{32}$")
JSON_IMPORT_MIGRATION = "import_properties_json_v1"


class PropertyDAO(SqliteDAO):
    def __init__(
        self,
        cheminBase: str | Path,
        storageDir: str | Path | None = None,
    ) -> None:
        super().__init__(cheminBase)
        self.storageDir = Path(storageDir) if storageDir is not None else None
        if self.storageDir is not None:
            self._import_legacy_json()

    def get_all(self) -> list[PropertyDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                """
                SELECT id, name, address, priceEur, surfaceM2, description, etatBienId
                FROM biens
                """
            ).fetchall()
        properties = [self._from_row(ligne) for ligne in lignes]
        return sorted(properties, key=lambda propertyDTO: propertyDTO.name.casefold())

    def get_by_id(self, propertyId: str) -> PropertyDTO:
        propertyId = self._validate_property_id(propertyId)
        with self.connect() as connection:
            ligne = connection.execute(
                """
                SELECT id, name, address, priceEur, surfaceM2, description, etatBienId
                FROM biens
                WHERE id = ?
                """,
                (propertyId,),
            ).fetchone()
        if ligne is None:
            raise KeyError(propertyId)
        return self._from_row(ligne)

    def create(self, propertyDTO: PropertyDTO) -> PropertyDTO:
        createdProperty = replace(propertyDTO, id=uuid4().hex)
        try:
            with self.connect() as connection:
                self._insert(connection, createdProperty)
        except sqlite3.IntegrityError as error:
            raise ValueError("L’état du bien sélectionné est introuvable.") from error
        return createdProperty

    def update(self, propertyId: str, propertyDTO: PropertyDTO) -> PropertyDTO:
        propertyId = self._validate_property_id(propertyId)
        updatedProperty = replace(propertyDTO, id=propertyId)
        try:
            with self.connect() as connection:
                curseur = connection.execute(
                    """
                    UPDATE biens
                    SET name = ?, address = ?, priceEur = ?, surfaceM2 = ?,
                        description = ?, etatBienId = ?
                    WHERE id = ?
                    """,
                    (
                        updatedProperty.name,
                        updatedProperty.address,
                        updatedProperty.priceEur,
                        updatedProperty.surfaceM2,
                        updatedProperty.description,
                        updatedProperty.etatBienId,
                        propertyId,
                    ),
                )
        except sqlite3.IntegrityError as error:
            raise ValueError("L’état du bien sélectionné est introuvable.") from error
        if curseur.rowcount == 0:
            raise KeyError(propertyId)
        return updatedProperty

    def delete(self, propertyId: str) -> None:
        propertyId = self._validate_property_id(propertyId)
        with self.connect() as connection:
            curseur = connection.execute(
                "DELETE FROM biens WHERE id = ?",
                (propertyId,),
            )
        if curseur.rowcount == 0:
            raise KeyError(propertyId)

    def _import_legacy_json(self) -> None:
        try:
            with self.connect() as connection:
                connection.execute("BEGIN IMMEDIATE")
                migration = connection.execute(
                    "SELECT 1 FROM appMigrations WHERE nom = ?",
                    (JSON_IMPORT_MIGRATION,),
                ).fetchone()
                if migration is not None:
                    return

                propertyFiles = sorted(self.storageDir.glob(f"*/{PROPERTY_FILE_NAME}"))
                dateImport = date.today().isoformat()
                for propertyFile in propertyFiles:
                    try:
                        data = json.loads(propertyFile.read_text(encoding="utf-8"))
                        propertyDTO = PropertyDTO.from_dict(data)
                        propertyId = self._validate_property_id(propertyDTO.id)
                        if propertyId != propertyFile.parent.name:
                            raise ValueError(
                                "L’identifiant du bien ne correspond pas à son dossier."
                            )
                    except (json.JSONDecodeError, ValueError) as error:
                        raise ValueError(
                            f"Import impossible pour {propertyFile}: {error}"
                        ) from error

                    self._insert(connection, propertyDTO)
                    locataireId = data.get("locataireId")
                    if locataireId is not None:
                        self._validate_locataire_id(locataireId)
                        locataire = connection.execute(
                            "SELECT 1 FROM locataire WHERE id = ?",
                            (locataireId,),
                        ).fetchone()
                        if locataire is None:
                            raise ValueError(
                                f"Import impossible pour {propertyFile}: "
                                "le locataire sélectionné est introuvable."
                            )
                        connection.execute(
                            """
                            INSERT INTO affectationsLocataires (
                                bienId, locataireId, dateDebut, dateFin
                            ) VALUES (?, ?, ?, NULL)
                            """,
                            (propertyId, locataireId, dateImport),
                        )

                connection.execute(
                    "INSERT INTO appMigrations (nom) VALUES (?)",
                    (JSON_IMPORT_MIGRATION,),
                )
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Import JSON impossible : une référence du bien est introuvable."
            ) from error

    def _insert(self, connection: sqlite3.Connection, propertyDTO: PropertyDTO) -> None:
        propertyId = self._validate_property_id(propertyDTO.id)
        connection.execute(
            """
            INSERT INTO biens (
                id, name, address, priceEur, surfaceM2, description, etatBienId
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                propertyId,
                propertyDTO.name,
                propertyDTO.address,
                propertyDTO.priceEur,
                propertyDTO.surfaceM2,
                propertyDTO.description,
                propertyDTO.etatBienId,
            ),
        )

    @staticmethod
    def _from_row(ligne: sqlite3.Row) -> PropertyDTO:
        return PropertyDTO(
            id=ligne["id"],
            name=ligne["name"],
            address=ligne["address"],
            priceEur=ligne["priceEur"],
            surfaceM2=ligne["surfaceM2"],
            description=ligne["description"],
            etatBienId=ligne["etatBienId"],
        )

    @staticmethod
    def _validate_property_id(propertyId: str | None) -> str:
        if (
            not isinstance(propertyId, str)
            or PROPERTY_ID_PATTERN.fullmatch(propertyId) is None
        ):
            raise ValueError("Identifiant de bien invalide.")
        return propertyId

    @staticmethod
    def _validate_locataire_id(locataireId: object) -> int:
        if (
            isinstance(locataireId, bool)
            or not isinstance(locataireId, int)
            or locataireId <= 0
        ):
            raise ValueError("locataireId doit être un entier strictement positif.")
        return locataireId
