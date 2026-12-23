import sqlite3
from dataclasses import replace

from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.intervention_dto import InterventionDTO


class InterventionDAO(SqliteDAO):
    def create(self, interventionDTO: InterventionDTO) -> InterventionDTO:
        bienId = self._required_bien_id(interventionDTO.bienId)
        try:
            with self.connect() as connection:
                self._ensure_property(connection, bienId)
                curseur = connection.execute(
                    """
                    INSERT INTO interventions (
                        bienId, typeIntervention, description, dateIntervention,
                        cout, statut, prestataire
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        bienId,
                        interventionDTO.typeIntervention,
                        interventionDTO.description,
                        interventionDTO.dateIntervention,
                        interventionDTO.cout,
                        interventionDTO.statut,
                        interventionDTO.prestataire,
                    ),
                )
        except sqlite3.IntegrityError as error:
            raise ValueError("Le bien sélectionné est introuvable.") from error
        return replace(interventionDTO, id=curseur.lastrowid, bienId=bienId)

    def get_all(self, bienId: str) -> list[InterventionDTO]:
        bienId = self._required_bien_id(bienId)
        with self.connect() as connection:
            self._ensure_property(connection, bienId)
            lignes = connection.execute(
                """
                SELECT id, bienId, typeIntervention, description, dateIntervention,
                       cout, statut, prestataire
                FROM interventions
                WHERE bienId = ?
                ORDER BY dateIntervention DESC, id DESC
                """,
                (bienId,),
            ).fetchall()
        return [self._from_row(ligne) for ligne in lignes]

    @staticmethod
    def _from_row(ligne: sqlite3.Row) -> InterventionDTO:
        return InterventionDTO(
            id=ligne["id"],
            bienId=ligne["bienId"],
            typeIntervention=ligne["typeIntervention"],
            description=ligne["description"],
            dateIntervention=ligne["dateIntervention"],
            cout=ligne["cout"],
            statut=ligne["statut"],
            prestataire=ligne["prestataire"],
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
