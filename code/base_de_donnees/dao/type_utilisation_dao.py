from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.type_utilisation_dto import TypeUtilisationDTO


class TypeUtilisationDAO(SqliteDAO):
    def getAll(self) -> list[TypeUtilisationDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom FROM typesUtilisation ORDER BY nom"
            ).fetchall()
        return [
            TypeUtilisationDTO(id=ligne["id"], nom=ligne["nom"])
            for ligne in lignes
        ]
