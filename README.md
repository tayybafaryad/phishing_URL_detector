# 🛡️ Phishing URL Detector

**An AI-Powered Machine Learning Web Application for Detecting Phishing URLs**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-red?logo=streamlit)](https://phishingwebsitedetector-superior.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit)](https://streamlit.io/)
[![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-green)](https://scikit-learn.org/)

## 🌐 Live Application

Try the deployed application:

**https://phishingwebsitedetector-superior.streamlit.app/**

## 📌 Project Overview

Phishing URL Detector is a Machine Learning-based web application developed using Python and Streamlit to identify potentially malicious and legitimate website URLs.

The system uses a trained Random Forest classification model and PhiUSIIL-based URL feature extraction techniques to analyze website characteristics and generate predictions.

The project aims to help users recognize potentially dangerous URLs and improve awareness of phishing threats.

## ✨ Key Features

- **Single URL Detection:** Analyze individual website URLs.
- **Bulk URL Detection:** Upload CSV files to analyze multiple URLs.
- **Machine Learning Classification:** Uses a trained Random Forest model.
- **URL Feature Extraction:** Extracts relevant website and URL characteristics.
- **Phishing Probability:** Displays the estimated phishing probability.
- **Google Sheets Logging:** Centrally records URL checks, predictions, probabilities, and errors.
- **Detection History:** Maintains previously checked URLs.
- **Error Handling:** Handles URL analysis and CSV processing errors.
- **Interactive Dashboard:** User-friendly Streamlit interface.

## 🧠 Machine Learning Model

| Component | Details |
|---|---|
| Algorithm | Random Forest Classifier |
| Dataset | PhiUSIIL Phishing URL Dataset |
| Feature Extraction | PhiUSIIL-based URL features |
| Data Splitting | Domain-based train/test split |
| Prediction Classes | Phishing / Legitimate |

Model performance should be evaluated using independent test data and real-world URL testing. Dataset accuracy does not guarantee perfect real-world detection.

## 🛠️ Technologies Used

- Python 3.12
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Joblib
- BeautifulSoup
- TLDExtract
- Requests
- Pillow
- Google Apps Script
- Google Sheets

## 📂 Project Structure

```text
phishing_website_detector/
│
├── app.py
├── features.py
├── phiusiil_features.py
├── phishing_detector_model.pkl
├── logo.png
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/tayybafaryad/phishing_website_detector.git
```

### 2. Navigate to the project directory

```bash
cd phishing_website_detector
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 📊 Google Sheets Integration

The application integrates Google Sheets with Google Apps Script to maintain centralized records of URL analysis.

The logging system records:

- Date and time
- Submitted URL
- Prediction (Phishing / Legitimate)
- Phishing probability
- Processing status
- Error details, when applicable

### Configuration

Google Sheets logging requires a deployed Google Apps Script Web App.

Configure the following secrets in your local `.streamlit/secrets.toml` file:

```toml
[google_sheets]
web_app_url = "YOUR_GOOGLE_APPS_SCRIPT_WEB_APP_URL"
secret_token = "YOUR_SECRET_TOKEN"
```

For Streamlit Cloud deployment, add the same configuration through the application's Secrets settings.

**Security Note:** Never upload `secrets.toml` or expose your secret token publicly. Keep the secret token consistent between the Streamlit application and Google Apps Script.

## 🔍 How It Works

1. The user enters a website URL or uploads a CSV file.
2. The system extracts relevant URL and website features.
3. The trained Random Forest model processes the extracted features.
4. The application classifies the URL as Phishing or Legitimate.
5. The application displays the prediction and estimated phishing probability.
6. URL analysis results and errors are logged to Google Sheets.

## ⚠️ Limitations

- Predictions depend on patterns learned from the training dataset.
- Newly developed phishing techniques may not always be detected.
- Internet connectivity may affect website feature extraction.
- Predictions should be treated as security indicators, not absolute guarantees.

## 🚀 Future Enhancements

- Improve real-world detection reliability.
- Expand and update the training dataset.
- Reduce false-positive and false-negative predictions.
- Enhance feature extraction techniques.
- Continuously evaluate model performance.

## 👥 Project Author & Team

**Project Author:**

- Tayyba Faryad

**Project Team Members:**

- Mafia Shafique
- Bisma Latif
- Ayesha Qayyum

**Program:** Bachelor of Science in Information Technology (BSIT)

## 📜 License

This project was developed for educational and academic purposes.

---

**Developed with Python, Machine Learning, and Streamlit.**
