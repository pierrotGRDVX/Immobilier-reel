const LOCATAIRES_API_URL = "/api/locataires";

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "Impossible de charger les locataires.");
    }
    return result;
}

async function chargerLocataires() {
    const pageStatus = document.querySelector("#statut-locataires");
    const locatairesTable = document.querySelector("#table-locataires");
    const locatairesTableBody = document.querySelector("#corps-table-locataires");

    pageStatus.textContent = "Chargement des locataires…";
    locatairesTable.hidden = true;
    locatairesTableBody.replaceChildren();

    try {
        const response = await fetch(LOCATAIRES_API_URL);
        const locataires = await readResponse(response);

        if (locataires.length === 0) {
            pageStatus.textContent = "Aucun locataire enregistré.";
            return;
        }

        for (const locataire of locataires) {
            const ligne = document.createElement("tr");
            ligne.classList.add("is-clickable");
            ligne.tabIndex = 0;
            ligne.setAttribute("role", "link");
            ligne.setAttribute(
                "aria-label",
                `Voir la fiche de ${locataire.nom} ${locataire.prenom}`
            );
            ligne.addEventListener("click", () => {
                window.location.href = `${locatairesTable.dataset.urlInfosLocataire}?id=${encodeURIComponent(locataire.id)}`;
            });
            ligne.addEventListener("keydown", (event) => {
                if (event.key === "Enter" || event.key === " ") {
                    event.preventDefault();
                    ligne.click();
                }
            });
            ligne.append(
                creerCellule(locataire.id),
                creerCellule(locataire.nom),
                creerCellule(locataire.prenom),
                creerCelluleSexe(locataire.sexe)
            );
            locatairesTableBody.appendChild(ligne);
        }

        locatairesTable.hidden = false;
        pageStatus.textContent = "";
    } catch {
        pageStatus.textContent = "Impossible de charger les locataires.";
        locatairesTable.hidden = true;
    }
}

function creerCellule(texte) {
    const cellule = document.createElement("td");
    cellule.textContent = texte;
    return cellule;
}

function creerCelluleSexe(sexe) {
    const cellule = document.createElement("td");
    const icone = document.createElement("i");
    const texteCache = document.createElement("span");
    let libelleSexe = "Non renseigné";
    let classeIcone = "fa-circle-question";

    if (sexe === "M") {
        libelleSexe = "Masculin";
        classeIcone = "fa-mars";
    } else if (sexe === "F") {
        libelleSexe = "Féminin";
        classeIcone = "fa-venus";
    }

    cellule.classList.add("has-text-centered");
    icone.classList.add("fa-solid", classeIcone);
    icone.setAttribute("aria-hidden", "true");
    icone.title = libelleSexe;
    texteCache.classList.add("is-sr-only");
    texteCache.textContent = libelleSexe;
    cellule.append(icone, texteCache);

    return cellule;
}

chargerLocataires();
