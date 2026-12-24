const LOCATAIRES_API_URL = "/api/locataires";

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "Impossible de charger les informations du locataire.");
    }
    return result;
}

async function chargerInfosLocataire() {
    const pageStatus = document.querySelector("#statut-infos-locataire");
    const infosLocataire = document.querySelector("#infos-locataire");
    const infoLocataireNom = document.querySelector("#info-locataire-nom");
    const infoLocatairePrenom = document.querySelector("#info-locataire-prenom");
    const infoLocataireDateNaissance = document.querySelector("#info-locataire-date-naissance");
    const infoLocataireSexe = document.querySelector("#info-locataire-sexe");
    const infoLocataireTelephone = document.querySelector("#info-locataire-telephone");
    const infoLocataireEmail = document.querySelector("#info-locataire-email");
    const locataireId = new URLSearchParams(window.location.search).get("id");

    if (!locataireId) {
        pageStatus.textContent = "Identifiant de locataire manquant.";
        infosLocataire.hidden = true;
        return;
    }

    pageStatus.textContent = "Chargement des informations du locataire…";
    infosLocataire.hidden = true;

    try {
        const response = await fetch(
            `${LOCATAIRES_API_URL}/${encodeURIComponent(locataireId)}`
        );
        const locataire = await readResponse(response);

        document.querySelector("h1").textContent = `${locataire.nom} ${locataire.prenom}`;
        document.title = `${locataire.nom} ${locataire.prenom} | Immobilier-reel`;
        infoLocataireNom.textContent = locataire.nom;
        infoLocatairePrenom.textContent = locataire.prenom;
        infoLocataireDateNaissance.textContent = locataire.dateNaissance
            ? locataire.dateNaissance.split("-").reverse().join("/")
            : "Non renseignée";
        infoLocataireTelephone.textContent = locataire.telephone;
        infoLocataireEmail.textContent = locataire.email;

        const icone = document.createElement("i");
        const texteCache = document.createElement("span");
        let libelleSexe = "Non renseigné";
        let classeIcone = "fa-circle-question";

        if (locataire.sexe === "M") {
            libelleSexe = "Masculin";
            classeIcone = "fa-mars";
        } else if (locataire.sexe === "F") {
            libelleSexe = "Féminin";
            classeIcone = "fa-venus";
        }

        icone.classList.add("fa-solid", classeIcone);
        icone.setAttribute("aria-hidden", "true");
        icone.title = libelleSexe;
        texteCache.classList.add("is-sr-only");
        texteCache.textContent = libelleSexe;
        infoLocataireSexe.replaceChildren(icone, texteCache);

        infosLocataire.hidden = false;
        pageStatus.textContent = "";
    } catch {
        pageStatus.textContent = "Impossible de charger les informations du locataire.";
        infosLocataire.hidden = true;
    }
}

chargerInfosLocataire();
