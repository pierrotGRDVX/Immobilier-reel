import sqlite3
from dataclasses import replace

from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.affectation_gestionnaire_dto import AffectationGestionnaireDTO


class AffectationGestionnaireDAO(SqliteDAO):
    def assign(
        self,
        affectationDTO: AffectationGestionnaireDTO,
    ) -> AffectationGestionnaireDTO:
        if affectationDTO.dateFin is not None:
            raise ValueError("dateFin est renseignée automatiquement lors du changement.")
        bienId = self._required_bien_id(affectationDTO.bienId)
        try:
            with self.connect() as connection:
                connection.execute("BEGIN IMMEDIATE")
                self._ensure_property(connection, bienId)
                self._ensure_gestionnaire(connection, affectationDTO.gestionnaireId)
                current = connection.execute(
                    """
                    SELECT id, gestionnaireId, dateDebut
                    FROM affectationsGestionnaires
                    WHERE bienId = ? AND dateFin IS NULL
                    """,
                    (bienId,),
                ).fetchone()
                if current is not None:
                    if current["gestionnaireId"] == affectationDTO.gestionnaireId:
                        raise ValueError("Le gestionnaire est déjà affecté à ce bien.")
                    if affectationDTO.dateDebut <= current["dateDebut"]:
                        raise ValueError(
                            "dateDebut doit être postérieure à l’affectation actuelle."
                        )
                overlap = connection.execute(
                    """
                    SELECT 1 FROM affectationsGestionnaires
                    WHERE bienId = ? AND dateFin IS NOT NULL AND dateFin > ?
                    LIMIT 1
                    """,
                    (bienId, affectationDTO.dateDebut),
                ).fetchone()
                if overlap is not None:
                    raise ValueError("La nouvelle affectation chevauche un historique existant.")
                if current is not None:
                    connection.execute(
                        "UPDATE affectationsGestionnaires SET dateFin = ? WHERE id = ?",
                        (affectationDTO.dateDebut, current["id"]),
                    )
                curseur = connection.execute(
                    """
                    INSERT INTO affectationsGestionnaires (
                        bienId, gestionnaireId, dateDebut, dateFin, numeroContrat
                    ) VALUES (?, ?, ?, NULL, ?)
                    """,
                    (
                        bienId,
                        affectationDTO.gestionnaireId,
                        affectationDTO.dateDebut,
                        affectationDTO.numeroContrat,
                    ),
                )
        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Le bien ou le gestionnaire sélectionné est introuvable."
            ) from error
        return replace(
            affectationDTO,
            id=curseur.lastrowid,
            bienId=bienId,
            dateFin=None,
        )

    def get_all(self, bienId: str) -> list[AffectationGestionnaireDTO]:
        bienId = self._required_bien_id(bienId)
        with self.connect() as connection:
            self._ensure_property(connection, bienId)
            lignes = connection.execute(
                """
                SELECT id, bienId, gestionnaireId, dateDebut, dateFin, numeroContrat
                FROM affectationsGestionnaires
                WHERE bienId = ?
                ORDER BY dateDebut DESC, id DESC
                """,
                (bienId,),
            ).fetchall()
        return [self._from_row(ligne) for ligne in lignes]

    def get_current(self, bienId: str) -> AffectationGestionnaireDTO | None:
        bienId = self._required_bien_id(bienId)
        with self.connect() as connection:
            self._ensure_property(connection, bienId)
            ligne = connection.execute(
                """
                SELECT id, bienId, gestionnaireId, dateDebut, dateFin, numeroContrat
                FROM affectationsGestionnaires
                WHERE bienId = ? AND dateFin IS NULL
                """,
                (bienId,),
            ).fetchone()
        return self._from_row(ligne) if ligne is not None else None

    def get_current_ids(self) -> dict[str, int]:
        with self.connect() as connection:
            lignes = connection.execute(
                """
                SELECT bienId, gestionnaireId FROM affectationsGestionnaires
                WHERE dateFin IS NULL
                """
            ).fetchall()
        return {ligne["bienId"]: ligne["gestionnaireId"] for ligne in lignes}

    @staticmethod
    def _from_row(ligne: sqlite3.Row) -> AffectationGestionnaireDTO:
        return AffectationGestionnaireDTO(
            id=ligne["id"],
            bienId=ligne["bienId"],
            gestionnaireId=ligne["gestionnaireId"],
            dateDebut=ligne["dateDebut"],
            dateFin=ligne["dateFin"],
            numeroContrat=ligne["numeroContrat"],
        )

    @staticmethod
    def _required_bien_id(bienId: str | None) -> str:
        if not isinstance(bienId, str) or not bienId:
            raise ValueError("bienId est obligatoire.")
        return bienId

    @staticmethod
    def _ensure_property(connection: sqlite3.Connection, bienId: str) -> None:
        propertyRow = connection.execute(
            "SELECT 1 FROM biens WHERE id = ?",
            (bienId,),
        ).fetchone()
        if propertyRow is None:
            raise KeyError(bienId)

    @staticmethod
    def _ensure_gestionnaire(
        connection: sqlite3.Connection,
        gestionnaireId: int,
    ) -> None:
        gestionnaire = connection.execute(
            "SELECT 1 FROM gestionnaireBien WHERE id = ?",
            (gestionnaireId,),
        ).fetchone()
        if gestionnaire is None:
            raise ValueError("Le gestionnaire sélectionné est introuvable.")
