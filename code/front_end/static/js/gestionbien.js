const pageStatus = document.querySelector("#page-status");
const biensTable = document.querySelector("#biens-table");
const biensTableBody = document.querySelector("#biens-table-body");

const PROPERTY_API_URL = "/api/properties";
const ETATS_BIEN_API_URL = "/api/etats-bien";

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

chargerBiens();
