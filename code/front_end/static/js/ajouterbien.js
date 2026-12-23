const API_URL = "/api/properties";
const TYPES_BIEN_API_URL = "/api/types-bien";
const TYPES_UTILISATION_API_URL = "/api/types-utilisation";
const VILLES_API_URL = "/api/villes";
const ADRESSES_API_URL = "/api/adresses";
const PROPRIOS_API_URL = "/api/proprios";
const ASSURANCES_API_URL = "/api/assurances";
const propertyForm = document.querySelector("#property-form");
const formStatus = document.querySelector("#form-status");
const adresseBienSelect = document.querySelector("#adresseBienId");
const adresseBienStatus = document.querySelector("#adresseBienStatus");
const hasGarage = document.querySelector("#hasGarage");
const hasGarageFerme = document.querySelector("#hasGarageFerme");
const typesBienFieldset = document.querySelector("#types-bien-fieldset");
const typesBienList = document.querySelector("#types-bien-list");
const typesBienStatus = document.querySelector("#types-bien-status");
const typesUtilisationFieldset = document.querySelector("#types-utilisation-fieldset");
const typesUtilisationList = document.querySelector("#types-utilisation-list");
const typesUtilisationStatus = document.querySelector("#types-utilisation-status");
const adresseModal = document.querySelector("#adresse-modal");
const adresseForm = document.querySelector("#adresse-form");
const villeSelect = document.querySelector("#villeId");
const adresseFormStatus = document.querySelector("#adresse-form-status");
const adresseStatus = document.querySelector("#adresse-status");
const ouvrirAdresseModalButton = document.querySelector("#ouvrir-adresse-modal");
const boutonFermeture = document.querySelector("#fermer-adresse-modal");
const boutonsFermeture = document.querySelectorAll(".js-fermer-modale");
const assuranceForm = document.querySelector("#assurance-form");
const assuranceFormStatus = document.querySelector("#assuranceFormStatus");
const proprioSelect = document.querySelector("#personneId");
const proprioStatus = document.querySelector("#proprioStatus");
const adresseSubmitButton = adresseForm.querySelector("button[type='submit']");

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
            const radioId = `type-bien-${typeBien.id}`;
            const label = document.createElement("label");
            label.className = "radio-option";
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
            const radioId = `type-utilisation-${typeUtilisation.id}`;
            const label = document.createElement("label");
            label.className = "radio-option";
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
    const submitButton = assuranceForm.querySelector("button[type='submit']");
    submitButton.disabled = true;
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
        submitButton.disabled = false;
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

async function enregistrerAssurance(event) {
    event.preventDefault();
    const submitButton = assuranceForm.querySelector("button[type='submit']");
    if (submitButton.disabled) {
        return;
    }

    const formData = new FormData(assuranceForm);
    const payload = {
        numeroAssure: formData.get("numeroAssure"),
        numeroContrat: formData.get("numeroContrat"),
        nomAgence: formData.get("nomAgence"),
        adresseAgence: formData.get("adresseAgence"),
        personneId: Number(formData.get("personneId"))
    };

    submitButton.disabled = true;
    assuranceFormStatus.textContent = "Enregistrement…";

    try {
        const reponse = await fetch(ASSURANCES_API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });
        await readResponse(reponse);
        assuranceForm.reset();
        assuranceFormStatus.textContent = "L’assurance a été enregistrée.";
    } catch (error) {
        assuranceFormStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible d’enregistrer l’assurance.";
    } finally {
        submitButton.disabled = false;
    }
}

async function handleFormSubmit(event) {
    event.preventDefault();
    const submitButton = propertyForm.querySelector("button[type='submit']");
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

    submitButton.disabled = true;
    formStatus.textContent = "Enregistrement…";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });
        await readResponse(response);
        propertyForm.reset();
        mettreAJourGarageFerme();
        formStatus.textContent = "Le bien a été enregistré.";
    } catch (error) {
        formStatus.textContent = error instanceof Error ? error.message : "Impossible d’enregistrer le bien.";
    } finally {
        submitButton.disabled = false;
    }
}

propertyForm.addEventListener("submit", handleFormSubmit);
adresseForm.addEventListener("submit", enregistrerAdresse);
assuranceForm.addEventListener("submit", enregistrerAssurance);
hasGarage.addEventListener("change", mettreAJourGarageFerme);
ouvrirAdresseModalButton.addEventListener("click", ouvrirModale);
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
chargerAdressesBien();
chargerTypesBien();
chargerTypesUtilisation();
chargerVilles();
chargerProprios();
