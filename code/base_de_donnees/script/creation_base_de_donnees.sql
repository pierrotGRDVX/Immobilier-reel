CREATE TABLE IF NOT EXISTS ville (
    ville TEXT NOT NULL,
    codePostal TEXT NOT NULL,
    PRIMARY KEY (ville, codePostal)
);
