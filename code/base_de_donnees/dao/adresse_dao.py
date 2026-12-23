import sqlite3

from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.adresse_dto import AdresseDTO


class AdresseDAO(SqliteDAO):
    def create(self, adresseDTO: AdresseDTO) -> AdresseDTO:
        try:
            with self.connect() as connection:
                curseur = connection.execute(
                    """
                    INSERT INTO adresses (villeId, nomRue, numeroRue, complement)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        adresseDTO.villeId,
                        adresseDTO.nomRue,
                        adresseDTO.numeroRue,
                        adresseDTO.complement,
                    ),
                )
        except sqlite3.IntegrityError as error:
            raise ValueError("La ville sélectionnée est introuvable.") from error

        return AdresseDTO(
            id=curseur.lastrowid,
            villeId=adresseDTO.villeId,
            nomRue=adresseDTO.nomRue,
            numeroRue=adresseDTO.numeroRue,
            complement=adresseDTO.complement,
        )
