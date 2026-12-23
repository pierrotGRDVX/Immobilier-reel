from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.ville_dto import VilleDTO


class VilleDAO(SqliteDAO):
    def getAll(self) -> list[VilleDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom, codePostal FROM villes ORDER BY nom, codePostal"
            ).fetchall()
        return [
            VilleDTO(id=ligne["id"], nom=ligne["nom"], codePostal=ligne["codePostal"])
            for ligne in lignes
        ]
