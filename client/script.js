
const API_URL = "/predict";

const uploadForm = document.getElementById("uploadForm");
const imageInput = document.getElementById("imageInput");
const preview = document.getElementById("preview");
const predictButton = document.getElementById("predictButton");

const result = document.getElementById("result");
const prediction = document.getElementById("prediction");
const confidence = document.getElementById("confidence");
const confidenceBar = document.getElementById("confidenceBar");
const errorMessage = document.getElementById("errorMessage");

let previewUrl = null;

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.hidden = false;
}

function validateFile(file) {
    if (!file) {
        return "Please select an image.";
    }

    const allowedTypes = [
        "image/jpeg",
        "image/png",
        "image/webp"
    ];

    if (!allowedTypes.includes(file.type)) {
        return "Only JPEG, PNG and WEBP images are allowed.";
    }

    if (file.size > 5 * 1024 * 1024) {
        return "Image must be smaller than 5 MB.";
    }

    return null;
}

// Display image preview
imageInput.addEventListener("change", () => {
    result.hidden = true;
    errorMessage.hidden = true;
    preview.hidden = true;

    if (previewUrl) {
        URL.revokeObjectURL(previewUrl);
        previewUrl = null;
    }

    const file = imageInput.files[0];

    if (!file) return;

    const error = validateFile(file);

    if (error) {
        showError(error);
        return;
    }

    previewUrl = URL.createObjectURL(file);
    preview.src = previewUrl;
    preview.hidden = false;
});

// Send image to Flask
uploadForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    result.hidden = true;
    errorMessage.hidden = true;

    const file = imageInput.files[0];
    const error = validateFile(file);

    if (error) {
        showError(error);
        return;
    }

    const formData = new FormData();
    formData.append("image", file);

    predictButton.disabled = true;
    imageInput.disabled = true;
    predictButton.textContent = "Analyzing Image...";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Prediction failed."
            );
        }

        prediction.textContent = `Prediction: ${data.label}`;

        confidence.textContent =
            `Model Confidence: ${data.confidence}%`;

        confidenceBar.style.width =
            `${data.confidence}%`;

        result.hidden = false;

    } catch (error) {
        showError(error.message);

    } finally {
        predictButton.disabled = false;
        imageInput.disabled = false;
        predictButton.textContent = "Classify Image";
    }
});
