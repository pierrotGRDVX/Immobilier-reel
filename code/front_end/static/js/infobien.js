const pageStatus = document.querySelector("#page-status");
const infosBien = document.querySelector("#infos-bien");
const infoNom = document.querySelector("#info-nom");
const infoPrix = document.querySelector("#info-prix");
const infoSurface = document.querySelector("#info-surface");
const infoDescription = document.querySelector("#info-description");
const infoEtat = document.querySelector("#info-etat");

const ETATS_BIEN_API_URL = "/api/etats-bien";

const propertyId = new URLSearchParams(window.location.search).get("id");

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
}

async function chargerInfosBien() {
    if (!propertyId) {
        pageStatus.textContent = "Identifiant de bien manquant.";
        return;
    }

    pageStatus.textContent = "Chargement des informations…";
    try {
        const [propertyResponse, etatsResponse] = await Promise.all([
            fetch(`/api/properties/${encodeURIComponent(propertyId)}`),
            fetch(ETATS_BIEN_API_URL),
        ]);

        const property = await readResponse(propertyResponse);
        const etats = await readResponse(etatsResponse);
        const etatsById = new Map(etats.map((etat) => [etat.id, etat.nom]));

        infoNom.textContent = property.name;
        infoPrix.textContent = property.priceEur;
        infoSurface.textContent = property.surfaceM2;
        infoDescription.textContent = property.description || "—";
        infoEtat.textContent = property.etatBienId
            ? etatsById.get(property.etatBienId) || "—"
            : "—";

        infosBien.hidden = false;
        pageStatus.textContent = "";
    } catch (error) {
        pageStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les informations du bien.";
        infosBien.hidden = true;
    }
}

chargerInfosBien();
