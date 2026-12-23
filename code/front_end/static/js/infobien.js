const pageStatus = document.querySelector("#page-status");
const infosBien = document.querySelector("#infos-bien");
const infoNom = document.querySelector("#info-nom");
const infoPrix = document.querySelector("#info-prix");
const infoSurface = document.querySelector("#info-surface");
const infoDescription = document.querySelector("#info-description");
const infoEtat = document.querySelector("#info-etat");
const infoProprietaire = document.querySelector("#info-proprietaire");
const locataireInfos = document.querySelector("#locataire-infos");
const locataireEmpty = document.querySelector("#locataire-empty");
const infoLocataireNom = document.querySelector("#info-locataire-nom");
const infoLocataireSexe = document.querySelector("#info-locataire-sexe");
const infoLocataireTelephone = document.querySelector("#info-locataire-telephone");
const infoLocataireEmail = document.querySelector("#info-locataire-email");
const ouvrirLocataireModalButton = document.querySelector("#ouvrir-locataire-modal");
const locataireStatus = document.querySelector("#locataire-status");
const infoGestionnaire = document.querySelector("#info-gestionnaire");
const infoNumeroContrat = document.querySelector("#info-numero-contrat");
const locataireModal = document.querySelector("#locataire-modal");
const locataireForm = document.querySelector("#locataire-form");
const locataireSelect = document.querySelector("#locataire-select");
const locataireFormStatus = document.querySelector("#locataire-form-status");
const locataireSubmitButton = document.querySelector("#enregistrer-locataire");
const fermerLocataireModalButton = document.querySelector("#fermer-locataire-modal");

const PROPERTY_API_URL = "/api/properties";
const ETATS_BIEN_API_URL = "/api/etats-bien";
const LOCATAIRES_API_URL = "/api/locataires";

const propertyId = new URLSearchParams(window.location.search).get("id");
let propertyCourante = null;
let locatairesCourants = [];

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
}

function nomComplet(personne) {
    if (!personne) {
        return "";
    }
    if (typeof personne === "string") {
        return personne;
    }
    return [personne.prenom, personne.nom].filter(Boolean).join(" ");
}

function valeurOuDefaut(valeur, defaut = "Non renseigné") {
    return valeur === null || valeur === undefined || valeur === ""
        ? defaut
        : String(valeur);
}

function remplirSelectLocataires(locataires) {
    locataireSelect.replaceChildren(new Option("Sélectionnez un locataire", ""));
    locataires.forEach((locataire) => {
        locataireSelect.add(new Option(nomComplet(locataire), locataire.id));
    });
    locataireSelect.disabled = locataires.length === 0;
    if (locataires.length === 0) {
        locataireSelect.replaceChildren(new Option("Aucun locataire enregistré", ""));
    }
    locataireSubmitButton.disabled = true;
}

function afficherRelations(property, locataires = []) {
    const proprietaire = property.proprietaire || property.proprio;
    const locataire = locataires.find((item) => item.id === property.locataireId)
        || property.locataire;
    const gestionnaire = property.gestionnaireBien || property.gestionnaire;
    const hasLocataire = Boolean(locataire);

    infoProprietaire.textContent = valeurOuDefaut(nomComplet(proprietaire));
    locataireInfos.hidden = !hasLocataire;
    locataireEmpty.hidden = hasLocataire;
    ouvrirLocataireModalButton.hidden = hasLocataire;
    infoLocataireNom.textContent = valeurOuDefaut(nomComplet(locataire));
    infoLocataireSexe.textContent = valeurOuDefaut(locataire?.sexe);
    infoLocataireTelephone.textContent = valeurOuDefaut(locataire?.telephone);
    infoLocataireEmail.textContent = valeurOuDefaut(locataire?.email);
    infoGestionnaire.textContent = nomComplet(gestionnaire) || "Aucun gestionnaire renseigné";
    infoNumeroContrat.textContent = valeurOuDefaut(
        property.numeroContrat ?? property.numeroContratGestionnaire,
        "—",
    );
}

function ouvrirModale() {
    locataireModal.classList.add("is-active");
    locataireModal.setAttribute("aria-hidden", "false");
    document.documentElement.classList.add("is-clipped");
    fermerLocataireModalButton.focus();
}

function fermerModale() {
    if (!locataireModal.classList.contains("is-active")) {
        return;
    }
    locataireModal.classList.remove("is-active");
    locataireModal.setAttribute("aria-hidden", "true");
    document.documentElement.classList.remove("is-clipped");
    if (!ouvrirLocataireModalButton.hidden) {
        ouvrirLocataireModalButton.focus();
    }
}

function ouvrirAffectationLocataire() {
    locataireForm.reset();
    locataireSubmitButton.disabled = true;
    locataireFormStatus.textContent = locatairesCourants.length === 0
        ? "Aucun locataire enregistré."
        : "";
    locataireStatus.textContent = "";
    ouvrirModale();
}

async function chargerInfosBien() {
    if (!propertyId) {
        pageStatus.textContent = "Identifiant de bien manquant.";
        return;
    }

    pageStatus.textContent = "Chargement des informations…";
    try {
        const [propertyResponse, etatsResponse, locatairesResponse] = await Promise.all([
            fetch(`${PROPERTY_API_URL}/${encodeURIComponent(propertyId)}`),
            fetch(ETATS_BIEN_API_URL),
            fetch(LOCATAIRES_API_URL),
        ]);

        const property = await readResponse(propertyResponse);
        const etats = await readResponse(etatsResponse);
        const locataires = await readResponse(locatairesResponse);
        const etatsById = new Map(etats.map((etat) => [etat.id, etat.nom]));
        propertyCourante = property;
        locatairesCourants = locataires;
        remplirSelectLocataires(locataires);

        infoNom.textContent = property.name;
        infoPrix.textContent = property.priceEur;
        infoSurface.textContent = property.surfaceM2;
        infoDescription.textContent = property.description || "—";
        infoEtat.textContent = property.etatBienId
            ? etatsById.get(property.etatBienId) || "—"
            : "—";
        afficherRelations(property, locataires);

        infosBien.hidden = false;
        pageStatus.textContent = "";
    } catch (error) {
        pageStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les informations du bien.";
        infosBien.hidden = true;
    }
}

async function enregistrerLocataire(event) {
    event.preventDefault();
    if (!propertyCourante || locataireSelect.value === "") {
        locataireFormStatus.textContent = "Veuillez sélectionner un locataire.";
        return;
    }

    const locataireId = Number(locataireSelect.value);
    locataireSubmitButton.disabled = true;
    locataireFormStatus.textContent = "Enregistrement…";

    try {
        const response = await fetch(
            `${PROPERTY_API_URL}/${encodeURIComponent(propertyId)}/affectations-locataires`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    locataireId,
                    dateDebut: new Date().toISOString().slice(0, 10)
                })
            }
        );
        const affectation = await readResponse(response);
        propertyCourante = { ...propertyCourante, locataireId: affectation.locataireId };
        afficherRelations(propertyCourante, locatairesCourants);
        locataireForm.reset();
        fermerModale();
        locataireFormStatus.textContent = "";
        locataireStatus.textContent = "Le locataire a été affecté au bien.";
    } catch (error) {
        locataireFormStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible d’affecter le locataire au bien.";
    } finally {
        locataireSubmitButton.disabled = locataireSelect.value === "";
    }
}

ouvrirLocataireModalButton.addEventListener("click", ouvrirAffectationLocataire);
locataireForm.addEventListener("submit", enregistrerLocataire);
locataireSelect.addEventListener("change", () => {
    locataireSubmitButton.disabled = locataireSelect.value === "";
});
document.querySelectorAll(".js-fermer-modale").forEach((bouton) => {
    bouton.addEventListener("click", fermerModale);
});
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        fermerModale();
    }
});

chargerInfosBien();
