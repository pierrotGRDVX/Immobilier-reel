from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.proprio_dto import ProprioDTO


class ProprioDAO(SqliteDAO):
    def getAll(self) -> list[ProprioDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom, prenom FROM proprio ORDER BY nom, prenom, id"
            ).fetchall()
        return [
            ProprioDTO(id=ligne["id"], nom=ligne["nom"], prenom=ligne["prenom"])
            for ligne in lignes
        ]
