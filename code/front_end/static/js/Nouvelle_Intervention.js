const PROPERTY_API_URL = "/api/properties";
const TYPE_INTERVENTION_API_URL = "/api/types-intervention";
const bienSelect = document.querySelector("#SLT_bien");
const bienStatus = document.querySelector("#bien-status");
const typeInterventionSelect = document.querySelector("#SLT_type_intervention");
const typeInterventionStatus = document.querySelector("#intervention-status");

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
}

async function chargerBiens() {
    bienSelect.disabled = true;
    bienStatus.textContent = "Chargement des biens…";

    try {
        const response = await fetch(PROPERTY_API_URL);
        const properties = await readResponse(response);
        const optionAttente = new Option("Sélectionnez un bien", "");
        bienSelect.replaceChildren(optionAttente);
        properties.forEach((property) => {
            bienSelect.add(new Option(`${property.name} — ${property.address}`, property.id));
        });

        bienSelect.disabled = properties.length === 0;
        if (properties.length === 0) {
            optionAttente.textContent = "Aucun bien enregistré";
            bienStatus.textContent = "Ajoutez d’abord un bien dans la gestion des biens.";
        } else {
            bienStatus.textContent = "";
        }
    } catch (error) {
        bienSelect.replaceChildren(new Option("Biens indisponibles", ""));
        bienSelect.disabled = true;
        bienStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les biens.";
    }
}

async function chargerTypesIntervention() {
    typeInterventionSelect.disabled = true;
    typeInterventionStatus.textContent = "Chargement des interventions…";

    try {
        const response = await fetch(TYPE_INTERVENTION_API_URL);
        const typesIntervention = await readResponse(response);
        const optionAttente = new Option("Sélectionnez une intervention", "");
        typeInterventionSelect.replaceChildren(optionAttente);
        typesIntervention.forEach((typeIntervention) => {
            typeInterventionSelect.add(new Option(typeIntervention.nom, typeIntervention.nom));
        });

        typeInterventionSelect.disabled = typesIntervention.length === 0;
        if (typesIntervention.length === 0) {
            optionAttente.textContent = "Aucun type d’intervention enregistré";
            typeInterventionStatus.textContent = "Aucun type d’intervention n’est disponible.";
        } else {
            typeInterventionStatus.textContent = "";
        }
    } catch (error) {
        typeInterventionSelect.replaceChildren(new Option("Interventions indisponibles", ""));
        typeInterventionSelect.disabled = true;
        typeInterventionStatus.textContent = error instanceof Error
            ? error.message
            : "Impossible de charger les types d’intervention.";
    }
}

chargerBiens();
chargerTypesIntervention();
