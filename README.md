# AI-Powered Cloud Image Classifier

## Project Overview

A cloud-based image classification application that uses a trained convolutional neural network (CNN) to distinguish between images of cats and dogs. Users can upload images through a web interface and receive predictions from a TensorFlow-powered Flask backend hosted on AWS Elastic Beanstalk.

## Live Application

[Launch AI Image Classifier](http://ai-image-classifier-env.eba-przyxqth.us-east-2.elasticbeanstalk.com/)

## Features

- Cat and dog image classification
- Interactive image upload interface
- Prediction results and confidence scores
- Image preprocessing and normalization
- Input validation and error handling
- Cloud-hosted machine learning inference

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| TensorFlow and Keras | Machine learning |
| Flask | REST API |
| Pillow | Image processing |
| NumPy | Numerical operations |
| HTML, CSS, JavaScript | Web interface |
| Google Colab | Model training and testing |
| AWS Elastic Beanstalk | Cloud deployment |
| Gunicorn | Production web server |
| Git and GitHub | Version control |

## System Architecture

```text
User
  |
Web Client (HTML, CSS, JavaScript)
  |
Flask REST API
  |
Image Validation and Preprocessing
  |
TensorFlow CNN Model
  |
Prediction Result
  |
Web Client
```

The frontend and backend are hosted together on AWS Elastic Beanstalk.

## Machine Learning Model

The model was developed using a convolutional neural network trained on the Dogs vs. Cats dataset from Kaggle.

The architecture incorporates:

- Convolutional layers
- Batch normalization
- Max pooling
- Global average pooling
- Dense layers
- Dropout
- Sigmoid activation for binary classification

Images are converted to RGB, resized to 256 × 256 pixels, and normalized before classification.

The trained model is saved as `cat_dog_model.keras`.

## Dataset

[Dogs vs. Cats – Kaggle](https://www.kaggle.com/datasets/salader/dogsvscats)

## Project Structure

```text
ai-image-classifier/
├── client/
│   ├── index.html
│   ├── script.js
│   └── style.css
├── server/
│   ├── app.py
│   └── cat_dog_model.keras
├── .platform/
├── application.py
├── requirements.txt
├── Procfile
├── .gitignore
└── README.md
```

## Running Locally

Create and activate a Python virtual environment on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the locally tested dependencies:

```powershell
python -m pip install flask==3.1.3 tensorflow==2.22.0 pillow==13.0.0 numpy==2.5.5
```

Start the Flask application:

```powershell
python -m flask --app application run
```

Open the application at:

```text
http://127.0.0.1:5000/
```

## Cloud Deployment

The application is deployed using AWS Elastic Beanstalk with Python 3.12 on Amazon Linux 2023.

The cloud environment uses a CPU-compatible TensorFlow package to perform inference without requiring a GPU.

During deployment, large TensorFlow package downloads repeatedly failed. To address this issue, a compatible Linux wheel was downloaded separately and bundled with the deployment package.

The wheel can be downloaded using:

```powershell
python -m pip download --only-binary=:all: --platform manylinux2014_x86_64 --python-version 3.12 --implementation cp --abi cp312 --no-deps tensorflow-cpu==2.20.0 -d wheels
```

The deployment bundle includes the application source code, trained model, dependencies, and server configuration.

Large dependency files and virtual environments are excluded from version control.

## Security and Validation

The application incorporates image validation and error handling to reject invalid uploads and handle image processing failures.

## Testing

The application was tested locally and after deployment to AWS. Testing included cat and dog image classification and invalid image uploads.

## Author

Justin Nchako

Software Engineering – Kennesaw State University

Developed for Cloud Software Development.