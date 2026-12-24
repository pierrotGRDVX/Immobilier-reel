const API_URL = "/api/properties";
const TYPES_BIEN_API_URL = "/api/types-bien";
const TYPES_UTILISATION_API_URL = "/api/types-utilisation";
const VILLES_API_URL = "/api/villes";
const ADRESSES_API_URL = "/api/adresses";
const PROPRIOS_API_URL = "/api/proprios";
const ASSURANCES_API_URL = "/api/assurances";
const propertyForm = document.querySelector("#formulaire-bien");
const boutonEnregistrementGlobal = document.querySelector("#enregistrement-global");
const enregistrementGlobalStatus = document.querySelector("#enregistrementGlobalStatus");
const adresseBienSelect = document.querySelector("#SLT_adresse_bien");
const adresseBienStatus = document.querySelector("#adresseBienStatus");
const hasGarage = document.querySelector("#IPT_garage");
const hasGarageFerme = document.querySelector("#IPT_garage_ferme");
const typesBienFieldset = document.querySelector("#types-bien-fieldset");
const typesBienList = document.querySelector("#types-bien-list");
const typesBienStatus = document.querySelector("#types-bien-status");
const typesUtilisationFieldset = document.querySelector("#types-utilisation-fieldset");
const typesUtilisationList = document.querySelector("#types-utilisation-list");
const typesUtilisationStatus = document.querySelector("#types-utilisation-status");
const adresseModal = document.querySelector("#adresse-modal");
const adresseForm = document.querySelector("#adresse-form");
const villeSelect = document.querySelector("#SLT_ville");
const adresseFormStatus = document.querySelector("#adresse-form-status");
const adresseStatus = document.querySelector("#adresse-status");
const ouvrirAdresseModalButton = document.querySelector("#ouvrir-adresse-modal");
const boutonFermeture = document.querySelector("#fermer-adresse-modal");
const boutonsFermeture = document.querySelectorAll(".js-fermer-modale");
const assuranceForm = document.querySelector("#assurance-form");
const proprioSelect = document.querySelector("#SLT_personne");
const proprioStatus = document.querySelector("#proprioStatus");
const adresseSubmitButton = adresseForm.querySelector("button[type='submit']");
const popupVille = document.querySelector("#popupVille");
const ouvrirVilleModalButton = document.querySelector("#ouvrir-ville-modal");

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
}

function ouvrirModale() {
    adresseStatus.textContent = "";
    adresseModal.classList.add("is-active");
    adresseModal.setAttribute("aria-hidden", "false");
    document.documentElement.classList.add("is-clipped");
    boutonFermeture.focus();
}

function fermerModale() {
    if (!adresseModal.classList.contains("is-active")) {
        return;
    }
    adresseModal.classList.remove("is-active");
    document.documentElement.classList.remove("is-clipped");
    ouvrirAdresseModalButton.focus();
    adresseModal.setAttribute("aria-hidden", "true");
}

function mettreAJourGarageFerme() {
    hasGarageFerme.disabled = !hasGarage.checked;
    if (hasGarageFerme.disabled) {
        hasGarageFerme.checked = false;
    }
}

async function chargerAdressesBien() {
    adresseBienSelect.disabled = true;
    adresseBienStatus.textContent = "Chargement des adresses…";

    try {
        const reponse = await fetch(ADRESSES_API_URL);
        const adresses = await readResponse(reponse);
        const optionAttente = new Option("Sélectionnez une adresse", "");
        adresseBienSelect.replaceChildren(optionAttente);
        adresses.forEach((adresse) => {
            adresseBienSelect.add(new Option(adresse.libelle, adresse.id));
        });

        adresseBienSelect.disabled = false;
        if (adresses.length === 0) {
            optionAttente.textContent = "Aucune adresse enregistrée";
            adresseBienStatus.textContent = "Utilisez « Ajouter adresse » pour créer une adresse.";
        } else {
            adresseBienStatus.textContent = "";
        }
    } catch (error) {
        adresseBienSelect.replaceChildren(new Option("Adresses indisponibles", ""));
        adresseBienSelect.disabled = false;
        adresseBienStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les adresses.";
    }
}

async function chargerTypesBien() {
    typesBienFieldset.disabled = true;
    typesBienStatus.textContent = "Chargement des types de bien…";

    try {
        const reponse = await fetch(TYPES_BIEN_API_URL);
        const typesBien = await readResponse(reponse);
        typesBienList.replaceChildren();
        typesBien.forEach((typeBien) => {
            const radioId = `RDO_type_bien_${typeBien.id}`;
            const label = document.createElement("label");
            label.className = "radio";
            label.htmlFor = radioId;

            const radio = document.createElement("input");
            radio.type = "radio";
            radio.name = "typeBienId";
            radio.id = radioId;
            radio.value = typeBien.id;
            label.append(radio, document.createTextNode(typeBien.nom));
            typesBienList.appendChild(label);
        });

        typesBienFieldset.disabled = typesBien.length === 0;
        typesBienStatus.textContent = typesBien.length === 0
            ? "Aucun type de bien enregistré."
            : "";
    } catch (error) {
        typesBienList.replaceChildren();
        typesBienFieldset.disabled = true;
        typesBienStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les types de bien.";
    }
}

async function chargerTypesUtilisation() {
    typesUtilisationFieldset.disabled = true;
    typesUtilisationStatus.textContent = "Chargement des types d’utilisation…";

    try {
        const reponse = await fetch(TYPES_UTILISATION_API_URL);
        const typesUtilisation = await readResponse(reponse);
        typesUtilisationList.replaceChildren();
        typesUtilisation.forEach((typeUtilisation) => {
            const radioId = `RDO_type_utilisation_${typeUtilisation.id}`;
            const label = document.createElement("label");
            label.className = "radio";
            label.htmlFor = radioId;

            const radio = document.createElement("input");
            radio.type = "radio";
            radio.name = "typeUtilisationId";
            radio.id = radioId;
            radio.value = typeUtilisation.id;
            label.append(radio, document.createTextNode(typeUtilisation.nom));
            typesUtilisationList.appendChild(label);
        });

        typesUtilisationFieldset.disabled = typesUtilisation.length === 0;
        typesUtilisationStatus.textContent = typesUtilisation.length === 0
            ? "Aucun type d’utilisation enregistré."
            : "";
    } catch (error) {
        typesUtilisationList.replaceChildren();
        typesUtilisationFieldset.disabled = true;
        typesUtilisationStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les types d’utilisation.";
    }
}

async function chargerVilles() {
    adresseSubmitButton.disabled = true;
    villeSelect.disabled = true;
    adresseFormStatus.textContent = "Chargement des villes…";

    try {
        const reponse = await fetch(VILLES_API_URL);
        const villes = await readResponse(reponse);
        const optionAttente = new Option("Sélectionnez une ville", "");
        villeSelect.replaceChildren(optionAttente);
        villes.forEach((ville) => {
            villeSelect.add(new Option(`${ville.codePostal} — ${ville.nom}`, ville.id));
        });

        if (villes.length === 0) {
            optionAttente.textContent = "Aucune ville enregistrée";
            adresseFormStatus.textContent = "Ajoutez d’abord une ville dans la base de données.";
        } else {
            adresseFormStatus.textContent = "";
        }
    } catch (error) {
        villeSelect.replaceChildren(new Option("Villes indisponibles", ""));
        adresseFormStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les villes.";
        adresseStatus.textContent = adresseFormStatus.textContent;
    } finally {
        villeSelect.disabled = false;
        adresseSubmitButton.disabled = true;
    }
}

async function chargerProprios() {
    proprioSelect.disabled = true;
    proprioStatus.textContent = "Chargement des propriétaires…";

    try {
        const reponse = await fetch(PROPRIOS_API_URL);
        const proprios = await readResponse(reponse);
        const optionAttente = new Option("Sélectionnez un propriétaire", "");
        proprioSelect.replaceChildren(optionAttente);
        proprios.forEach((proprio) => {
            proprioSelect.add(new Option(`${proprio.prenom} ${proprio.nom}`, proprio.id));
        });

        if (proprios.length === 0) {
            optionAttente.textContent = "Aucun propriétaire enregistré";
            proprioStatus.textContent = "Ajoutez d’abord un propriétaire dans la table proprio.";
        } else {
            proprioStatus.textContent = "";
        }
    } catch (error) {
        proprioSelect.replaceChildren(new Option("Propriétaires indisponibles", ""));
        proprioStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les propriétaires.";
    } finally {
        proprioSelect.disabled = false;
    }
}

async function enregistrerAdresse(event) {
    event.preventDefault();
    if (adresseSubmitButton.disabled) {
        return;
    }

    const formData = new FormData(adresseForm);
    const payload = {
        villeId: Number(formData.get("villeId")),
        nomRue: formData.get("nomRue"),
        numeroRue: formData.get("numeroRue"),
        complement: formData.get("complement")
    };

    adresseSubmitButton.disabled = true;
    adresseFormStatus.textContent = "Enregistrement…";

    try {
        const reponse = await fetch(ADRESSES_API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });
        const adresseCreee = await readResponse(reponse);
        adresseForm.reset();
        fermerModale();
        adresseFormStatus.textContent = "";
        await chargerAdressesBien();
        adresseBienSelect.value = String(adresseCreee.id);
        adresseStatus.textContent = "L’adresse a été enregistrée.";
    } catch (error) {
        adresseFormStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible d’enregistrer l’adresse.";
    } finally {
        adresseSubmitButton.disabled = villeSelect.value === "";
    }
}

async function envoyerBien() {
    const formData = new FormData(propertyForm);
    const adresseSelectionnee = adresseBienSelect.selectedOptions[0];
    const payload = {
        name: formData.get("name"),
        address: adresseBienSelect.value !== "" && adresseSelectionnee
            ? adresseSelectionnee.textContent
            : "",
        priceEur: Number(formData.get("priceEur")),
        surfaceM2: Number(formData.get("surfaceM2")),
        description: formData.get("description")
    };
    const reponse = await fetch(API_URL, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    });
    return readResponse(reponse);
}

async function envoyerAssurance() {
    const formData = new FormData(assuranceForm);
    const payload = {
        numeroAssure: formData.get("numeroAssure"),
        numeroContrat: formData.get("numeroContrat"),
        nomAgence: formData.get("nomAgence"),
        adresseAgence: formData.get("adresseAgence"),
        personneId: Number(formData.get("personneId"))
    };
    const reponse = await fetch(ASSURANCES_API_URL, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    });
    return readResponse(reponse);
}

async function supprimerBien(bienId) {
    const reponse = await fetch(`${API_URL}/${bienId}`, {
        method: "DELETE"
    });
    if (!reponse.ok) {
        throw new Error("Impossible d’annuler le bien créé.");
    }
}

async function enregistrerGlobal(event) {
    event.preventDefault();
    if (boutonEnregistrementGlobal.disabled) {
        return;
    }

    const estBienValide = propertyForm.reportValidity() && adresseBienSelect.value !== "";
    const estAssuranceValide = assuranceForm.reportValidity() && proprioSelect.value !== "";
    if (!estBienValide || !estAssuranceValide) {
        enregistrementGlobalStatus.textContent = "Veuillez remplir tous les champs obligatoires.";
        return;
    }

    boutonEnregistrementGlobal.disabled = true;
    enregistrementGlobalStatus.textContent = "Enregistrement…";
    let bienCree = null;

    try {
        bienCree = await envoyerBien();
        await envoyerAssurance();
    } catch (error) {
        const messageErreur = error instanceof Error
            ? error.message
            : "L’enregistrement a échoué.";
        if (bienCree === null) {
            enregistrementGlobalStatus.textContent = messageErreur;
            return;
        }

        try {
            await supprimerBien(bienCree.id);
            enregistrementGlobalStatus.textContent = `${messageErreur} Le bien n’a pas été enregistré.`;
        } catch {
            enregistrementGlobalStatus.textContent = `${messageErreur} Le bien ${bienCree.id} a été enregistré et n’a pas pu être annulé.`;
        }
        return;
    } finally {
        boutonEnregistrementGlobal.disabled = false;
    }

    propertyForm.reset();
    assuranceForm.reset();
    mettreAJourGarageFerme();
    enregistrementGlobalStatus.textContent = "Le bien et l’assurance ont été enregistrés.";
}

propertyForm.addEventListener("submit", enregistrerGlobal);
adresseForm.addEventListener("submit", enregistrerAdresse);
assuranceForm.addEventListener("submit", enregistrerGlobal);
boutonEnregistrementGlobal.addEventListener("click", enregistrerGlobal);
hasGarage.addEventListener("change", mettreAJourGarageFerme);
ouvrirAdresseModalButton.addEventListener("click", ouvrirModale);
ouvrirVilleModalButton.addEventListener("click", () => {
    popupVille.showModal();
});
villeSelect.addEventListener("change", () => {
    adresseSubmitButton.disabled = villeSelect.value === "";
});
boutonsFermeture.forEach((bouton) => bouton.addEventListener("click", fermerModale));
document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
        fermerModale();
    }
});
mettreAJourGarageFerme();
chargerTypesBien();
chargerTypesUtilisation();
chargerVilles();
Promise.all([chargerAdressesBien(), chargerProprios()]).finally(() => {
    boutonEnregistrementGlobal.disabled = false;
});
popupVille.showModal();
