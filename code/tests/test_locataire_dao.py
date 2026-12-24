import sqlite3
import tempfile
import unittest
from pathlib import Path

from base_de_donnees.dao.locataire_dao import LocataireDAO
from base_de_donnees.dto.locataire_dto import LocataireDTO


class LocataireDAOTest(unittest.TestCase):
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.cheminBase = Path(self.tempDir.name) / "bdd_test.db"
        self.locataireDAO = LocataireDAO(self.cheminBase)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_create_locataire_persists_all_fields(self):
        locataireDTO = LocataireDTO(
            nom="Dupont",
            prenom="Jean",
            dateNaissance="2000-01-31",
            sexe="M",
            telephone="0612345678",
            email="jean.dupont@example.com",
        )

        locataireCree = self.locataireDAO.create(locataireDTO)

        self.assertIsNotNone(locataireCree.id)
        self.assertEqual(self.locataireDAO.get_by_id(locataireCree.id), locataireCree)
        with self.locataireDAO.connect() as connection:
            ligne = connection.execute(
                """
                SELECT nom, prenom, dateNaissance, sexe, telephone, email
                FROM locataire
                """
            ).fetchone()
        self.assertEqual(
            tuple(ligne),
            ("Dupont", "Jean", "2000-01-31", "M", "0612345678", "jean.dupont@example.com"),
        )

    def test_get_by_id_rejects_unknown_locataire(self):
        with self.assertRaises(KeyError):
            self.locataireDAO.get_by_id(999)

    def test_get_all_returns_locataires_sorted_by_name(self):
        with self.locataireDAO.connect() as connection:
            connection.execute(
                "INSERT INTO locataire (nom, prenom, sexe, telephone, email) VALUES (?, ?, ?, ?, ?)",
                ("Martin", "Bob", "M", "0611111111", "bob.martin@example.com"),
            )
            connection.execute(
                "INSERT INTO locataire (nom, prenom, sexe, telephone, email) VALUES (?, ?, ?, ?, ?)",
                ("Durand", "Alice", "F", "0622222222", "alice.durand@example.com"),
            )

        locataires = self.locataireDAO.getAll()

        self.assertEqual(
            [(locataire.nom, locataire.prenom) for locataire in locataires],
            [("Durand", "Alice"), ("Martin", "Bob")],
        )

    def test_migration_adds_date_naissance(self):
        self.cheminBase.unlink()
        connection = sqlite3.connect(self.cheminBase)
        with connection:
            connection.execute(
                """
                CREATE TABLE locataire (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL,
                    sexe TEXT NOT NULL,
                    telephone TEXT NOT NULL,
                    email TEXT NOT NULL
                )
                """
            )
            connection.execute(
                "INSERT INTO locataire (nom, prenom, sexe, telephone, email) VALUES (?, ?, ?, ?, ?)",
                ("Dupont", "Jean", "M", "0612345678", "jean.dupont@example.com"),
            )
        connection.close()

        self.locataireDAO = LocataireDAO(self.cheminBase)

        with self.locataireDAO.connect() as connection:
            colonnesLocataire = connection.execute(
                "PRAGMA table_info(locataire)"
            ).fetchall()
            ligne = connection.execute(
                "SELECT nom, dateNaissance FROM locataire"
            ).fetchone()

        self.assertTrue(
            any(ligne["name"] == "dateNaissance" for ligne in colonnesLocataire)
        )
        self.assertEqual(tuple(ligne), ("Dupont", None))


if __name__ == "__main__":
    unittest.main()
