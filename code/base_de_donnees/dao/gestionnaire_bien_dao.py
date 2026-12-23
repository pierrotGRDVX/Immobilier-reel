from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.gestionnaire_bien_dto import GestionnaireBienDTO


class GestionnaireBienDAO(SqliteDAO):
    def create(self, gestionnaireBienDTO: GestionnaireBienDTO) -> GestionnaireBienDTO:
        with self.connect() as connection:
            curseur = connection.execute(
                """
                INSERT INTO gestionnaireBien (nom, adresse)
                VALUES (?, ?)
                """,
                (
                    gestionnaireBienDTO.nom,
                    gestionnaireBienDTO.adresse,
                ),
            )

        return GestionnaireBienDTO(
            id=curseur.lastrowid,
            nom=gestionnaireBienDTO.nom,
            adresse=gestionnaireBienDTO.adresse,
        )

    def getAll(self) -> list[GestionnaireBienDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom, adresse FROM gestionnaireBien ORDER BY nom, id"
            ).fetchall()
        return [
            GestionnaireBienDTO(
                id=ligne["id"],
                nom=ligne["nom"],
                adresse=ligne["adresse"],
            )
            for ligne in lignes
        ]
