from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.type_intervention_dto import TypeInterventionDTO


class TypeInterventionDAO(SqliteDAO):
    def getAll(self) -> list[TypeInterventionDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                "SELECT id, nom FROM typesIntervention ORDER BY nom"
            ).fetchall()
        return [
            TypeInterventionDTO(id=ligne["id"], nom=ligne["nom"])
            for ligne in lignes
        ]
