const pageStatus = document.querySelector("#page-status");
const biensTable = document.querySelector("#biens-table");
const biensTableBody = document.querySelector("#biens-table-body");

const PROPERTY_API_URL = "/api/properties";
const ETATS_BIEN_API_URL = "/api/etats-bien";
const GESTIONNAIRES_BIEN_API_URL = "/api/gestionnaires-bien";
const LOCATAIRES_API_URL = "/api/locataires";

const gestionnaireModal = document.querySelector("#gestionnaire-modal");
const gestionnaireForm = document.querySelector("#gestionnaire-form");
const gestionnaireFormStatus = document.querySelector("#gestionnaire-form-status");
const gestionnaireStatus = document.querySelector("#gestionnaire-status");
const ouvrirGestionnaireModalButton = document.querySelector("#ouvrir-gestionnaire-modal");
const fermerGestionnaireModalButton = document.querySelector("#fermer-gestionnaire-modal");

const locataireModal = document.querySelector("#locataire-modal");
const locataireForm = document.querySelector("#locataire-form");
const locataireFormStatus = document.querySelector("#locataire-form-status");
const locataireStatus = document.querySelector("#locataire-status");
const ouvrirLocataireModalButton = document.querySelector("#ouvrir-locataire-modal");
const fermerLocataireModalButton = document.querySelector("#fermer-locataire-modal");

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
}

function ouvrirModale(modale, boutonFermeture) {
    modale.classList.add("is-active");
    modale.setAttribute("aria-hidden", "false");
    document.documentElement.classList.add("is-clipped");
    boutonFermeture.focus();
}

function fermerModale(modale, boutonOuvrir) {
    if (!modale.classList.contains("is-active")) {
        return;
    }
    modale.classList.remove("is-active");
    document.documentElement.classList.remove("is-clipped");
    boutonOuvrir.focus();
    modale.setAttribute("aria-hidden", "true");
}

function fermerModales() {
    fermerModale(gestionnaireModal, ouvrirGestionnaireModalButton);
    fermerModale(locataireModal, ouvrirLocataireModalButton);
}

function getOccupationLabel(etatNom) {
    if (!etatNom) return "—";
    return etatNom === "Occupée" ? "Oui" : "Non";
}

function getEtatLabel(etatNom) {
    if (!etatNom) return "—";
    if (etatNom === "En travaux") return "En travaux";
    if (etatNom === "En rénovation") return "En rénovation";
    return "En état";
}

async function chargerBiens() {
    pageStatus.textContent = "Chargement des biens…";
    try {
        const [propertiesResponse, etatsResponse] = await Promise.all([
            fetch(PROPERTY_API_URL),
            fetch(ETATS_BIEN_API_URL),
        ]);

        if (!propertiesResponse.ok) {
            throw new Error("Impossible de charger les biens.");
        }
        if (!etatsResponse.ok) {
            throw new Error("Impossible de charger les états de bien.");
        }

        const properties = await propertiesResponse.json();
        const etats = await etatsResponse.json();
        const etatsById = new Map(etats.map((etat) => [etat.id, etat.nom]));

        biensTableBody.replaceChildren();

        if (properties.length === 0) {
            pageStatus.textContent = "Aucun bien enregistré.";
            biensTable.hidden = true;
            return;
        }

        for (const property of properties) {
            const etatNom = property.etatBienId ? etatsById.get(property.etatBienId) : null;
            const row = document.createElement("tr");
            row.classList.add("is-clickable");
            row.tabIndex = 0;
            row.setAttribute("role", "link");
            row.addEventListener("click", () => {
                window.location.href = `${biensTable.dataset.urlInfo}?id=${encodeURIComponent(property.id)}`;
            });
            row.addEventListener("keydown", (event) => {
                if (event.key === "Enter" || event.key === " ") {
                    event.preventDefault();
                    row.click();
                }
            });

            const addressCell = document.createElement("td");
            addressCell.textContent = property.address;
            row.appendChild(addressCell);

            const occupationCell = document.createElement("td");
            occupationCell.textContent = getOccupationLabel(etatNom);
            row.appendChild(occupationCell);

            const etatCell = document.createElement("td");
            etatCell.textContent = getEtatLabel(etatNom);
            row.appendChild(etatCell);

            biensTableBody.appendChild(row);
        }

        biensTable.hidden = false;
        pageStatus.textContent = "";
    } catch (error) {
        pageStatus.textContent = error.message;
        biensTable.hidden = true;
    }
}

async function enregistrerGestionnaire(event) {
    event.preventDefault();

    const formData = new FormData(gestionnaireForm);
    const payload = {
        nom: formData.get("nom"),
        adresse: formData.get("adresse")
    };

    const submitButton = gestionnaireForm.querySelector("button[type='submit']");
    submitButton.disabled = true;
    gestionnaireFormStatus.textContent = "Enregistrement…";

    try {
        const reponse = await fetch(GESTIONNAIRES_BIEN_API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });
        await readResponse(reponse);
        gestionnaireForm.reset();
        fermerModale(gestionnaireModal, ouvrirGestionnaireModalButton);
        gestionnaireFormStatus.textContent = "";
        gestionnaireStatus.textContent = "Le gestionnaire de biens a été enregistré.";
    } catch (error) {
        gestionnaireFormStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible d’enregistrer le gestionnaire de biens.";
    } finally {
        submitButton.disabled = false;
    }
}

async function enregistrerLocataire(event) {
    event.preventDefault();

    const formData = new FormData(locataireForm);
    const payload = {
        nom: formData.get("nom"),
        prenom: formData.get("prenom"),
        dateNaissance: formData.get("dateNaissance") || null,
        sexe: formData.get("sexe"),
        telephone: formData.get("telephone"),
        email: formData.get("email")
    };

    const submitButton = locataireForm.querySelector("button[type='submit']");
    submitButton.disabled = true;
    locataireFormStatus.textContent = "Enregistrement…";

    try {
        const reponse = await fetch(LOCATAIRES_API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });
        await readResponse(reponse);
        locataireForm.reset();
        fermerModale(locataireModal, ouvrirLocataireModalButton);
        locataireFormStatus.textContent = "";
        locataireStatus.textContent = "Le locataire a été enregistré.";
    } catch (error) {
        locataireFormStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible d’enregistrer le locataire.";
    } finally {
        submitButton.disabled = false;
    }
}

gestionnaireForm.addEventListener("submit", enregistrerGestionnaire);
locataireForm.addEventListener("submit", enregistrerLocataire);
ouvrirGestionnaireModalButton.addEventListener("click", () => {
    gestionnaireStatus.textContent = "";
    ouvrirModale(gestionnaireModal, fermerGestionnaireModalButton);
});
ouvrirLocataireModalButton.addEventListener("click", () => {
    locataireStatus.textContent = "";
    ouvrirModale(locataireModal, fermerLocataireModalButton);
});
document.querySelectorAll(".js-fermer-modale").forEach((bouton) => {
    bouton.addEventListener("click", fermerModales);
});
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        fermerModales();
    }
});

chargerBiens();
