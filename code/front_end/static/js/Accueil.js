const API_URL = "/api/properties";
const propertyForm = document.querySelector("#formulaire-bien");
const propertyList = document.querySelector("#liste-biens");
const formStatus = document.querySelector("#statut-formulaire");
const listStatus = document.querySelector("#statut-liste");
const priceFormatter = new Intl.NumberFormat("fr-FR", {
    style: "currency",
    currency: "EUR"
});

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
}

function createPropertyItem(property) {
    const item = document.createElement("li");
    item.className = "column box";

    const title = document.createElement("h3");
    title.className = "titre-box title is-5";
    title.textContent = property.name;

    const address = document.createElement("p");
    address.textContent = property.address;

    const details = document.createElement("p");
    details.className = "has-text-primary has-text-weight-bold";
    details.textContent = `${priceFormatter.format(property.priceEur)} — ${property.surfaceM2} m²`;

    item.append(title, address, details);

    if (property.description) {
        const description = document.createElement("p");
        description.textContent = property.description;
        item.appendChild(description);
    }

    return item;
}

function renderProperties(properties) {
    propertyList.replaceChildren();

    if (properties.length === 0) {
        listStatus.textContent = "Aucun bien enregistré.";
        return;
    }

    listStatus.textContent = `${properties.length} bien(s) enregistré(s).`;
    const fragment = document.createDocumentFragment();
    properties.forEach((property) => fragment.appendChild(createPropertyItem(property)));
    propertyList.appendChild(fragment);
}

async function loadProperties() {
    listStatus.textContent = "Chargement des biens…";

    try {
        const response = await fetch(API_URL);
        const properties = await readResponse(response);
        renderProperties(properties);
    } catch (error) {
        propertyList.replaceChildren();
        listStatus.textContent = error instanceof Error ? error.message : "Impossible de charger les biens.";
    }
}

async function handleFormSubmit(event) {
    event.preventDefault();
    const submitButton = propertyForm.querySelector("button[type='submit']");
    const formData = new FormData(propertyForm);
    const payload = {
        name: formData.get("name"),
        address: formData.get("address"),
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
        formStatus.textContent = "Le bien a été enregistré.";
        await loadProperties();
    } catch (error) {
        formStatus.textContent = error instanceof Error ? error.message : "Impossible d’enregistrer le bien.";
    } finally {
        submitButton.disabled = false;
    }
}

propertyForm.addEventListener("submit", handleFormSubmit);
loadProperties();
