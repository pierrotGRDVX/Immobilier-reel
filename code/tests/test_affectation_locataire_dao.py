import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.affectation_locataire_dao import AffectationLocataireDAO
from base_de_donnees.dao.locataire_dao import LocataireDAO
from base_de_donnees.dao.property_dao import PropertyDAO
from base_de_donnees.dto.affectation_locataire_dto import AffectationLocataireDTO
from base_de_donnees.dto.locataire_dto import LocataireDTO
from base_de_donnees.dto.property_dto import PropertyDTO


class AffectationLocataireDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.propertyDAO = PropertyDAO(self.cheminBase)
        self.locataireDAO = LocataireDAO(self.cheminBase)
        self.affectationDAO = AffectationLocataireDAO(self.cheminBase)
        self.property = self.propertyDAO.create(
            PropertyDTO(
                name="Appartement test",
                address="1 rue du Test",
                priceEur=100000,
                surfaceM2=50,
            )
        )
        self.firstLocataire = self.create_locataire("Dupont", "Jean")
        self.secondLocataire = self.create_locataire("Martin", "Bob")

    def tearDown(self):
        self.tempDir.cleanup()

    def create_locataire(self, nom, prenom):
        return self.locataireDAO.create(
            LocataireDTO(
                nom=nom,
                prenom=prenom,
                sexe="M",
                telephone="0612345678",
                email=f"{prenom.lower()}@example.com",
            )
        )

    def affectation(self, locataireId, dateDebut, dateFin=None):
        return AffectationLocataireDTO(
            bienId=self.property.id,
            locataireId=locataireId,
            dateDebut=dateDebut,
            dateFin=dateFin,
        )

    def test_change_closes_previous_assignment_and_keeps_history(self):
        first = self.affectationDAO.assign(
            self.affectation(self.firstLocataire.id, "2026-01-01")
        )
        second = self.affectationDAO.assign(
            self.affectation(self.secondLocataire.id, "2026-02-01")
        )

        current = self.affectationDAO.get_current(self.property.id)
        history = self.affectationDAO.get_all(self.property.id)
        self.assertEqual(current.id, second.id)
        self.assertEqual(current.locataireId, self.secondLocataire.id)
        self.assertEqual(len(history), 2)
        self.assertEqual(history[1].id, first.id)
        self.assertEqual(history[1].dateFin, "2026-02-01")
        self.assertEqual(
            self.affectationDAO.get_current_ids(),
            {self.property.id: self.secondLocataire.id},
        )
        with self.affectationDAO.connect() as connection:
            activeCount = connection.execute(
                """
                SELECT COUNT(*) FROM affectationsLocataires
                WHERE bienId = ? AND dateFin IS NULL
                """,
                (self.property.id,),
            ).fetchone()[0]
        self.assertEqual(activeCount, 1)

    def test_same_locataire_and_retroactive_change_are_rejected(self):
        self.affectationDAO.assign(
            self.affectation(self.firstLocataire.id, "2026-01-01")
        )

        with self.assertRaisesRegex(ValueError, "déjà affecté"):
            self.affectationDAO.assign(
                self.affectation(self.firstLocataire.id, "2026-02-01")
            )
        with self.assertRaisesRegex(ValueError, "postérieure"):
            self.affectationDAO.assign(
                self.affectation(self.secondLocataire.id, "2026-01-01")
            )
        self.assertEqual(
            self.affectationDAO.get_current(self.property.id).locataireId,
            self.firstLocataire.id,
        )

    def test_overlapping_closed_history_is_rejected(self):
        with self.affectationDAO.connect() as connection:
            connection.execute(
                """
                INSERT INTO affectationsLocataires (
                    bienId, locataireId, dateDebut, dateFin
                ) VALUES (?, ?, '2026-01-01', '2026-02-01')
                """,
                (self.property.id, self.firstLocataire.id),
            )

        with self.assertRaisesRegex(ValueError, "chevauche"):
            self.affectationDAO.assign(
                self.affectation(self.secondLocataire.id, "2026-01-15")
            )

    def test_unknown_locataire_and_client_end_date_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "locataire"):
            self.affectationDAO.assign(self.affectation(999, "2026-01-01"))
        with self.assertRaisesRegex(ValueError, "automatiquement"):
            self.affectationDAO.assign(
                self.affectation(
                    self.firstLocataire.id,
                    "2026-01-01",
                    "2026-02-01",
                )
            )


if __name__ == "__main__":
    unittest.main()
