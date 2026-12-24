import sqlite3

from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.adresse_dto import AdresseDTO
from base_de_donnees.dto.adresse_formatee_dto import AdresseFormateeDTO


class AdresseDAO(SqliteDAO):
    def getAllFormatees(self) -> list[AdresseFormateeDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                """
                SELECT adresses.id, adresses.numeroRue, adresses.nomRue,
                       adresses.complement, villes.codePostal,
                       villes.nom AS nomVille
                FROM adresses
                JOIN villes ON villes.id = adresses.villeId
                ORDER BY villes.nom, villes.codePostal,
                         adresses.nomRue, adresses.numeroRue, adresses.id
                """
            ).fetchall()
        return [
            AdresseFormateeDTO(
                id=ligne["id"],
                libelle=self._formaterAdresse(ligne),
            )
            for ligne in lignes
        ]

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

    @staticmethod
    def _formaterAdresse(ligne: sqlite3.Row) -> str:
        complement = f", {ligne['complement']}" if ligne["complement"] else ""
        return (
            f"{ligne['numeroRue'] + ' ' if ligne['numeroRue'] else ''}"
            f"{ligne['nomRue']}{complement}, "
            f"{ligne['codePostal']} {ligne['nomVille']}"
        )
