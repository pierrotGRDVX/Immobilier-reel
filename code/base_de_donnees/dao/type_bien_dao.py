from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.type_bien_dto import TypeBienDTO


class TypeBienDAO(SqliteDAO):
    def getAll(self) -> list[TypeBienDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom FROM typesBien ORDER BY nom"
            ).fetchall()
        return [
            TypeBienDTO(id=ligne["id"], nom=ligne["nom"])
            for ligne in lignes
        ]
