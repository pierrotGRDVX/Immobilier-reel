from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.etat_bien_dto import EtatBienDTO


class EtatBienDAO(SqliteDAO):
    def getAll(self) -> list[EtatBienDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom FROM etatsBien ORDER BY id"
            ).fetchall()
        return [
            EtatBienDTO(id=ligne["id"], nom=ligne["nom"])
            for ligne in lignes
        ]
