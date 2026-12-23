import sqlite3

from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.assurance_dto import AssuranceDTO


class AssuranceDAO(SqliteDAO):
    def create(self, assuranceDTO: AssuranceDTO) -> AssuranceDTO:
        try:
            with self.connect() as connection:
                curseur = connection.execute(
                    """
                    INSERT INTO assurancesProprietaireNonOccupant (
                        numeroAssure, numeroContrat, nomAgence, adresseAgence, personneId
                    )
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        assuranceDTO.numeroAssure,
                        assuranceDTO.numeroContrat,
                        assuranceDTO.nomAgence,
                        assuranceDTO.adresseAgence,
                        assuranceDTO.personneId,
                    ),
                )
        except sqlite3.IntegrityError as error:
            raise ValueError("Le propriétaire sélectionné est introuvable.") from error

        return AssuranceDTO(
            id=curseur.lastrowid,
            numeroAssure=assuranceDTO.numeroAssure,
            numeroContrat=assuranceDTO.numeroContrat,
            nomAgence=assuranceDTO.nomAgence,
            adresseAgence=assuranceDTO.adresseAgence,
            personneId=assuranceDTO.personneId,
        )
