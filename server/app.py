
from flask import Flask, jsonify, request, send_from_directory
from pathlib import Path
from PIL import Image, UnidentifiedImageError
import tensorflow as tf
import numpy as np
import warnings
import io

CLIENT_DIR = Path(__file__).resolve().parent.parent / "client"

app = Flask(
    __name__,
    static_folder=str(CLIENT_DIR),
    static_url_path="/static"
)

# Security configuration
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}
MAX_DIMENSION = 4096
MIN_DIMENSION = 32
IMG_SIZE = (256, 256)

# Load trained model
MODEL_PATH = Path(__file__).resolve().parent / "cat_dog_model.keras"

model = tf.keras.models.load_model(
    MODEL_PATH,
    compile=False
)

print("Model loaded successfully!")


@app.route("/", methods=["GET"])
def home():
    return send_from_directory(CLIENT_DIR, "index.html")

@app.route("/style.css")
def stylesheet():
    return send_from_directory(CLIENT_DIR, "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory(CLIENT_DIR, "script.js")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "model_loaded": True,
        "input_shape": list(model.input_shape)
    })


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "Upload exceeds the 5 MB limit."
    }), 413


@app.route("/predict", methods=["POST"])
def predict():

    # Check whether a file was provided
    if "image" not in request.files:
        return jsonify({
            "error": "No image was provided."
        }), 400

    file = request.files["image"]

    # Check for an empty filename
    if not file.filename:
        return jsonify({
            "error": "No file was selected."
        }), 400

    # Validate and preprocess the image
    try:
        image_bytes = file.read()

        with warnings.catch_warnings():
            warnings.simplefilter(
                "error", Image.DecompressionBombWarning
            )

            with Image.open(io.BytesIO(image_bytes)) as image:

                # Validate actual image format
                if image.format not in ALLOWED_FORMATS:
                    return jsonify({
                        "error": "Only JPEG, PNG and WEBP images are allowed."
                    }), 400

                width, height = image.size

                # Validate image dimensions
                if width < MIN_DIMENSION or height < MIN_DIMENSION:
                    return jsonify({
                        "error": "Image dimensions are too small."
                    }), 400

                if width > MAX_DIMENSION or height > MAX_DIMENSION:
                    return jsonify({
                        "error": "Image dimensions are too large."
                    }), 400

                # Verify image integrity
                image.verify()

            # Reopen after verification
            with Image.open(io.BytesIO(image_bytes)) as image:
                image = image.convert("RGB")
                image = image.resize(IMG_SIZE)

                image_array = np.array(
                    image, dtype=np.float32
                ) / 255.0

                image_array = np.expand_dims(
                    image_array, axis=0
                )

    except (
        UnidentifiedImageError,
        Image.DecompressionBombError,
        Image.DecompressionBombWarning,
        OSError,
        ValueError,
        SyntaxError
    ):
        return jsonify({
            "error": "Invalid or corrupted image."
        }), 400

    # Generate prediction
    try:
        prediction = float(
            model.predict(image_array, verbose=0)[0][0]
        )

        label = "Dog" if prediction >= 0.5 else "Cat"

        confidence = (
            prediction if label == "Dog"
            else 1 - prediction
        )

        return jsonify({
            "label": label,
            "confidence": round(confidence * 100, 2)
        }), 200

    except Exception:
        app.logger.exception("Prediction failed")

        return jsonify({
            "error": "Unable to process prediction."
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
