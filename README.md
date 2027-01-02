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

Phishing URL Detector is a Machine Learning-based web application developed using Python and Streamlit to identify potentially phishing and legitimate website URLs.

The system uses a trained Random Forest classification model and PhiUSIIL-based URL and webpage feature extraction techniques to analyze website characteristics and generate predictions.

The project aims to help users recognize potentially dangerous URLs and improve awareness of phishing threats.

## ✨ Key Features

- **Single URL Detection:** Analyze individual website URLs.
- **Bulk URL Detection:** Upload CSV files to analyze multiple URLs.
- **Machine Learning Classification:** Uses a trained Random Forest model.
- **URL and Webpage Feature Extraction:** Extracts relevant URL, domain and webpage characteristics when accessible.
- **Phishing Probability:** Displays the estimated phishing probability.
- **Google Sheets Logging:** Centrally records URL checks, predictions, probabilities, and errors.
- **Detection History:** Maintains previously checked URLs.
- **Error Handling:** Handles inaccessible websites, URL analysis and CSV processing errors.
- **Interactive Dashboard:** User-friendly Streamlit interface.

## 🧠 Machine Learning Model

| Component | Details |
|---|---|
| Algorithm | Random Forest Classifier |
| Dataset | PhiUSIIL Phishing URL (Website) Dataset |
| Dataset Size | 235,795 Records |
| Dataset Columns | 56 |
| Target Labels | 0 = Phishing, 1 = Legitimate |
| Feature Extraction | PhiUSIIL-based URL and webpage features |
| Data Splitting | Domain-aware train/test split |
| Prediction Classes | Phishing / Legitimate |

Model performance is evaluated using accuracy, precision, recall, F1-score and a confusion matrix. Real-world URL testing is also important because dataset accuracy does not guarantee perfect real-world detection.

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
- GitHub
- Streamlit Community Cloud

## 📂 Project Structure

```text
phishing_URL_detector/
│
├── app.py
├── features.py
├── phiusiil_features.py
├── url_features_v5.py
├── phishing_detector_model.pkl
├── phishing_detector_model_v5_compressed.pkl
├── logo.png
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
└── .devcontainer/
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

### 3. Create a Python 3.12 virtual environment

```powershell
py -3.12 -m venv .venv312
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.\.venv312\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Run the application

```powershell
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

For Streamlit Community Cloud deployment, add the same configuration through the application's Secrets settings.

**Security Note:** Never upload `secrets.toml` or expose your secret token publicly. Keep the secret token consistent between the Streamlit application and Google Apps Script.

## 🔍 How It Works

1. The user enters a website URL or uploads a CSV file.
2. The system extracts the required URL and webpage-related features.
3. The saved preprocessing pipeline prepares the extracted features.
4. The trained Random Forest model processes the features.
5. The application classifies the URL as Phishing or Legitimate.
6. The application displays the prediction and estimated phishing probability.
7. URL analysis results and applicable errors are logged to Google Sheets.

If a website cannot be accessed or the required webpage information cannot be collected reliably, the application may display an access or analysis error.

## ⚠️ Limitations

- Predictions depend on patterns learned from the training dataset.
- Newly developed phishing techniques may not always be detected.
- Some websites block automated requests or require bot verification.
- Internet connectivity may affect webpage feature extraction.
- False-positive and false-negative predictions are possible.
- A Legitimate prediction does not guarantee that a website is completely safe.

## 🚀 Future Enhancements

- Improve real-world detection reliability.
- Expand and update the training dataset.
- Reduce false-positive and false-negative predictions.
- Enhance feature extraction techniques.
- Continuously evaluate model performance.

## 👥 Project Author & Team

**Project Author / Group Leader:**

- Tayyba Faryad

**Project Team Members:**

- Ayesha Qayyum
- Bisma Latif
- Mafia Shafique

**Program:** Bachelor of Science in Information Technology (BSIT)

**Section:** BSIT-6A

**University:** Superior University, Lahore, Pakistan

## 📜 License

This project was developed for educational and academic purposes.

---

**Developed with Python, Machine Learning, and Streamlit.**S
