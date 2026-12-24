from base_de_donnees.dao.sqlite_dao import SqliteDAO
from base_de_donnees.dto.locataire_dto import LocataireDTO


class LocataireDAO(SqliteDAO):
    def create(self, locataireDTO: LocataireDTO) -> LocataireDTO:
        with self.connect() as connection:
            curseur = connection.execute(
                """
                INSERT INTO locataire (
                    nom, prenom, dateNaissance, sexe, telephone, email
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    locataireDTO.nom,
                    locataireDTO.prenom,
                    locataireDTO.dateNaissance,
                    locataireDTO.sexe,
                    locataireDTO.telephone,
                    locataireDTO.email,
                ),
            )

        return LocataireDTO(
            id=curseur.lastrowid,
            nom=locataireDTO.nom,
            prenom=locataireDTO.prenom,
            dateNaissance=locataireDTO.dateNaissance,
            sexe=locataireDTO.sexe,
            telephone=locataireDTO.telephone,
            email=locataireDTO.email,
        )

    def get_by_id(self, locataireId: int) -> LocataireDTO:
        with self.connect() as connection:
            ligne = connection.execute(
                """
                SELECT id, nom, prenom, dateNaissance, sexe, telephone, email
                FROM locataire WHERE id = ?
                """,
                (locataireId,),
            ).fetchone()
        if ligne is None:
            raise KeyError(locataireId)
        return LocataireDTO(
            id=ligne["id"],
            nom=ligne["nom"],
            prenom=ligne["prenom"],
            dateNaissance=ligne["dateNaissance"],
            sexe=ligne["sexe"],
            telephone=ligne["telephone"],
            email=ligne["email"],
        )

    def getAll(self) -> list[LocataireDTO]:
        with self.connect() as connection:
            lignes = connection.execute(
                """
                SELECT id, nom, prenom, dateNaissance, sexe, telephone, email
                FROM locataire ORDER BY nom, prenom, id
                """
            ).fetchall()
        return [
            LocataireDTO(
                id=ligne["id"],
                nom=ligne["nom"],
                prenom=ligne["prenom"],
                dateNaissance=ligne["dateNaissance"],
                sexe=ligne["sexe"],
                telephone=ligne["telephone"],
                email=ligne["email"],
            )
            for ligne in lignes
        ]
