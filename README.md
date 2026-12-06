# AI-Powered Cat and Dog Image Classifier

## Overview

A cloud-ready web application that uses a trained Convolutional Neural Network (CNN) to classify uploaded images as cats or dogs. The application integrates a TensorFlow machine learning model with a Flask REST API and an interactive web interface.

## Features

- AI-powered image classification
- Image upload and preview
- Classification confidence scores
- Server-side image validation
- File size, format, and dimension restrictions
- Corrupted image detection
- REST API with JSON responses

## Technologies

- Python
- TensorFlow and Keras
- Flask
- NumPy
- Pillow
- HTML, CSS, and JavaScript
- Google Colab
- Kaggle

## Machine Learning Model

The CNN was trained using the Dogs vs. Cats dataset from Kaggle. Images are resized to 256 × 256 pixels and normalized before classification.

The model uses convolutional layers, batch normalization, max pooling, global average pooling, dropout, and sigmoid activation for binary classification.

Dataset: https://www.kaggle.com/datasets/salader/dogsvscats

## Run Locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Start the application using `python server/app.py`.
5. Open http://localhost:5000 in a web browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Web client |
| GET | /health | Service health and model status |
| POST | /predict | Classifies an uploaded image |

## Security

The application validates uploaded image formats, dimensions, file sizes, and image integrity before processing. Invalid requests are rejected with appropriate HTTP status codes.

## Limitations

The model is trained for binary classification and may classify unrelated images as either a cat or dog. Confidence scores do not guarantee prediction accuracy.

## Author

Justin Nchako

Kennesaw State University — Cloud Software Development