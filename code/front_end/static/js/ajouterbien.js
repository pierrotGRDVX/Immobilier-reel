const API_URL = "/api/properties";
const propertyForm = document.querySelector("#property-form");
const formStatus = document.querySelector("#form-status");
const popupVille = document.querySelector("#popupVille");

async function readResponse(response) {
    const result = await response.json();
    if (!response.ok) {
        throw new Error(result.error || "La requête a échoué.");
    }
    return result;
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
    } catch (error) {
        formStatus.textContent = error instanceof Error ? error.message : "Impossible d’enregistrer le bien.";
    } finally {
        submitButton.disabled = false;
    }
}

propertyForm.addEventListener("submit", handleFormSubmit);
popupVille.showModal();
