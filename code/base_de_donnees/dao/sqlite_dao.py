import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path


class SqliteDAO:
    def __init__(self, cheminBase: str | Path) -> None:
        self.cheminBase = Path(cheminBase)
        self.cheminBase.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as connection:
            tableTypesBienExistante = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'typesBien'"
            ).fetchone()
            tableTypesUtilisationExistante = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'typesUtilisation'"
            ).fetchone()
            tableTypesInterventionExistante = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'typesIntervention'"
            ).fetchone()
            tableEtatsBienExistante = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'etatsBien'"
            ).fetchone()
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS villes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    codePostal TEXT NOT NULL,
                    UNIQUE (nom, codePostal)
                );

                CREATE TABLE IF NOT EXISTS typesBien (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL UNIQUE
                );

                CREATE TABLE IF NOT EXISTS typesUtilisation (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL UNIQUE
                );

                CREATE TABLE IF NOT EXISTS typesIntervention (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL UNIQUE
                );

                CREATE TABLE IF NOT EXISTS etatsBien (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL UNIQUE
                );

                CREATE TABLE IF NOT EXISTS biens (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    address TEXT NOT NULL,
                    priceEur REAL NOT NULL CHECK (priceEur >= 0),
                    surfaceM2 REAL NOT NULL CHECK (surfaceM2 > 0),
                    description TEXT NOT NULL DEFAULT '',
                    etatBienId INTEGER,
                    FOREIGN KEY (etatBienId) REFERENCES etatsBien (id)
                );

                CREATE TABLE IF NOT EXISTS appMigrations (
                    nom TEXT PRIMARY KEY,
                    appliqueeLe TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS proprio (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS locataire (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prenom TEXT NOT NULL,
                    dateNaissance TEXT,
                    sexe TEXT NOT NULL,
                    telephone TEXT NOT NULL,
                    email TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS gestionnaireBien (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    adresse TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS interventions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    bienId TEXT NOT NULL,
                    typeIntervention TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    dateIntervention TEXT NOT NULL,
                    cout REAL CHECK (cout IS NULL OR cout >= 0),
                    statut TEXT NOT NULL,
                    prestataire TEXT NOT NULL DEFAULT '',
                    FOREIGN KEY (bienId) REFERENCES biens (id) ON DELETE CASCADE
                );

                CREATE INDEX IF NOT EXISTS idxInterventionsBienDate
                    ON interventions (bienId, dateIntervention DESC);

                CREATE TABLE IF NOT EXISTS affectationsLocataires (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    bienId TEXT NOT NULL,
                    locataireId INTEGER NOT NULL,
                    dateDebut TEXT NOT NULL,
                    dateFin TEXT,
                    FOREIGN KEY (bienId) REFERENCES biens (id) ON DELETE CASCADE,
                    FOREIGN KEY (locataireId) REFERENCES locataire (id),
                    CHECK (dateFin IS NULL OR dateFin > dateDebut)
                );

                CREATE UNIQUE INDEX IF NOT EXISTS idxAffectationLocataireActive
                    ON affectationsLocataires (bienId) WHERE dateFin IS NULL;

                CREATE INDEX IF NOT EXISTS idxAffectationsLocatairesBienDates
                    ON affectationsLocataires (bienId, dateDebut, dateFin);

                CREATE TABLE IF NOT EXISTS affectationsGestionnaires (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    bienId TEXT NOT NULL,
                    gestionnaireId INTEGER NOT NULL,
                    dateDebut TEXT NOT NULL,
                    dateFin TEXT,
                    numeroContrat TEXT NOT NULL DEFAULT '',
                    FOREIGN KEY (bienId) REFERENCES biens (id) ON DELETE CASCADE,
                    FOREIGN KEY (gestionnaireId) REFERENCES gestionnaireBien (id),
                    CHECK (dateFin IS NULL OR dateFin > dateDebut)
                );

                CREATE UNIQUE INDEX IF NOT EXISTS idxAffectationGestionnaireActive
                    ON affectationsGestionnaires (bienId) WHERE dateFin IS NULL;

                CREATE INDEX IF NOT EXISTS idxAffectationsGestionnairesBienDates
                    ON affectationsGestionnaires (bienId, dateDebut, dateFin);

                CREATE TABLE IF NOT EXISTS assurancesProprietaireNonOccupant (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    numeroAssure TEXT NOT NULL,
                    numeroContrat TEXT NOT NULL,
                    nomAgence TEXT NOT NULL,
                    adresseAgence TEXT NOT NULL,
                    personneId INTEGER NOT NULL,
                    FOREIGN KEY (personneId) REFERENCES proprio (id)
                );

                CREATE TABLE IF NOT EXISTS adresses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    villeId INTEGER NOT NULL,
                    nomRue TEXT NOT NULL,
                    numeroRue TEXT NOT NULL,
                    complement TEXT NOT NULL DEFAULT '',
                    FOREIGN KEY (villeId) REFERENCES villes (id)
                );
                """
            )
            colonnesLocataire = connection.execute(
                "PRAGMA table_info(locataire)"
            ).fetchall()
            if not any(
                ligne["name"] == "dateNaissance" for ligne in colonnesLocataire
            ):
                connection.execute(
                    "ALTER TABLE locataire ADD COLUMN dateNaissance TEXT"
                )
            if tableTypesBienExistante is None:
                connection.executemany(
                    "INSERT INTO typesBien (nom) VALUES (?)",
                    [
                        ("Appartement",),
                        ("Maison",),
                        ("Terrain",),
                        ("Local commercial",),
                    ],
                )
            if tableTypesUtilisationExistante is None:
                connection.executemany(
                    "INSERT INTO typesUtilisation (nom) VALUES (?)",
                    [
                        ("Location nue",),
                        ("Location meublée",),
                        ("Logement principal",),
                        ("Maison secondaire",),
                    ],
                )
            if tableTypesInterventionExistante is None:
                connection.executemany(
                    "INSERT INTO typesIntervention (nom) VALUES (?)",
                    [
                        ("Plomberie",),
                        ("Électricité",),
                        ("Chauffage",),
                        ("Serrurerie",),
                        ("Peinture",),
                        ("Nettoyage",),
                        ("Autres",),
                    ],
                )
            if tableEtatsBienExistante is None:
                connection.executemany(
                    "INSERT INTO etatsBien (nom) VALUES (?)",
                    [
                        ("Occupée",),
                        ("Non occupée",),
                        ("En travaux",),
                        ("En rénovation",),
                    ],
                )

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.cheminBase)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()
