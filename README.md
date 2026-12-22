# AI_Health

A comprehensive, web-based AI healthcare diagnostic assistant combining multiple deep learning and machine learning models with **image segmentation**, **Grad-CAM visual explainability**, and **sensor API integration**.

## Key Features

- **Brain Tumor Detection & Segmentation** (`utils/brain.py`) – Deep learning MRI classification with tumor **segmentation** masks and **Grad-CAM** heatmap overlays to highlight affected regions for interpretability.
- **Chest X-Ray / COVID-19 Classification** (`utils/chest.py`, `chest.ipynb`, `chest_classification.ipynb`) – Image classification for chest radiography with visual explainability.
- **Skin Disease Classification** (`skin.ipynb`, `skin_efficientnet.ipynb`) – Deep learning image classification notebooks utilizing EfficientNet and related architectures.
- **Diabetes Risk Prediction** (`diabetes.py`, `utils/diabetes.py`) – Machine learning risk assessment based on clinical parameters.
- **Heart Disease Risk Prediction** (`heart_app.py`, `utils/heart.py`) – Predictive modeling for cardiovascular risk evaluation.
- **Sensor API Integration** (`sensor_api.py`) – Supports ingestion of physiological/IoT telemetry data for real-time health monitoring.
- **Insights & Reporting** (`utils/insights.py`) – Generates readable diagnostic summaries and downloadable/viewable PDF reports (e.g., `Brain_Tumor_Report_*.pdf`).
- **Database & Multi-Role Web Interface** (`database.py`, `templates/`) – SQLite-backed persistence (`database.db`, `medical_ai.db`) with dedicated views for patients, doctors, and admins (login, signup, dashboard, prediction history, and report pages).

## Project Structure

~~~text
AI_Health/
├── app.py                        # Main Flask web application
├── run.py                        # Application runner / entry point
├── database.py                   # Database setup & helper functions
├── sensor_api.py                 # API endpoint for sensor/IoT data
├── diabetes.py                   # Diabetes prediction module
├── heart_app.py                  # Heart disease prediction module
├── Dockerfile                    # Docker container configuration
├── .dockerignore                 # Files excluded from Docker build context
├── requirements.txt              # Python package dependencies
├── .python-version               # Python version specification
├── database.db                   # SQLite database
├── medical_ai.db                 # SQLite database for medical/AI records
├── chest.ipynb                   # Chest X-ray experimentation notebook
├── chest_classification.ipynb    # Chest classification training notebook
├── skin.ipynb                    # Skin disease experimentation notebook
├── skin_efficientnet.ipynb       # Skin disease EfficientNet training notebook
├── utils/
│   ├── brain.py                  # Brain tumor prediction, segmentation & Grad-CAM
│   ├── chest.py                  # Chest X-ray classification utilities
│   ├── diabetes.py               # Diabetes risk prediction helpers
│   ├── heart.py                  # Heart disease prediction helpers
│   └── insights.py               # Diagnostic insights & reporting helpers
├── templates/                    # HTML templates (landing, login, signup, patient, doctor, admin, history, report)
├── static/                       # CSS, JS, and static assets (generated uploads ignored)
├── notebooks/                    # Additional Jupyter notebooks for training & evaluation
├── models/                       # Trained model files (large binaries excluded via .gitignore)
├── chest_small_classifier/       # Chest classifier artifacts
└── results/                      # Evaluation outputs & visualizations
~~~

## Quick Start with Docker (Recommended)

1. **Clone the repository:**
   ~~~bash
   git clone https://github.com/bhavyasrivootla/AI_Health.git
   cd AI_Health
   ~~~

2. **Add the trained model files:**
   Download the model files from [Google Drive](https://drive.google.com/drive/folders/1tZ9_WfV0ADdDFmMEUhA_v74NCdUyyLC6?usp=sharing) and place them inside the `models/` folder.

3. **Build and run the container:**
   ~~~bash
   docker build -t ai-health .
   docker run -p 5000:5000 ai-health
   ~~~

4. **Open in browser:**
   Visit `http://localhost:5000`

## Manual Setup & Installation

1. **Clone the repository:**
   ~~~bash
   git clone https://github.com/bhavyasrivootla/AI_Health.git
   cd AI_Health
   ~~~

2. **Create and activate a virtual environment:**
   ~~~bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ~~~

3. **Install dependencies:**
   ~~~bash
   pip install -r requirements.txt
   ~~~

4. **Add the excluded models & datasets:**
   Due to GitHub's file size limits, large trained models and datasets are excluded via `.gitignore`. Place your local copies in the following locations before running the app:
   - `models/` (download from [Google Drive](https://drive.google.com/drive/folders/1tZ9_WfV0ADdDFmMEUhA_v74NCdUyyLC6?usp=sharing))
   - `notebooks/brain_savedmodel/`
   - `COVID-19_Radiography_Dataset/` (required only if re-running training notebooks)

5. **Run the application:**
   ~~~bash
   python app.py
   ~~~
   Then open `http://127.0.0.1:5000` in your browser.

## Tech Stack

- **Backend & API:** Python, Flask, SQLite
- **Deep Learning & Explainability:** TensorFlow / Keras, EfficientNet, Image Segmentation, Grad-CAM
- **Machine Learning & Data:** Scikit-learn, NumPy, Pandas, OpenCV / Pillow, Jupyter Notebooks
- **Frontend:** HTML, CSS, JavaScript
- **Containerization:** Docker

## Notes

- Virtual environments (`.venv/`, `.venv_old/`, `venv/`), generated uploads (`static/uploads/`), and large model binaries (`*.keras`, `notebooks/brain_savedmodel/`) are intentionally excluded via `.gitignore`.
- *Disclaimer: This project is for educational and research purposes only and is not a substitute for professional medical advice or diagnosis.*
