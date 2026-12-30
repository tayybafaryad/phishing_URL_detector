# Phishing Website Detector

**A Machine Learning-Based Web Application for Detecting Phishing URLs**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-red?logo=streamlit)](https://phishingwebsitedetector-tayyba.streamlit.app)

## Live Application

Try the application here:

**https://phishingwebsitedetector-tayyba.streamlit.app**

## About the Project

Phishing Website Detector is a machine learning-based web application developed using Python and Streamlit. It analyzes website URLs and predicts whether they are potentially phishing or legitimate.

The application uses a trained Random Forest classification model and extracts 19 URL-based features to make predictions.

## Key Features

- **Single URL Detection:** Analyze individual website URLs.
- **Bulk URL Detection:** Upload a CSV file to check multiple URLs.
- **Machine Learning Classification:** Uses a trained Random Forest model.
- **URL Feature Extraction:** Extracts 19 URL-based characteristics.
- **Phishing Probability:** Displays the estimated phishing probability.
- **Detection History:** Keeps a record of previously checked URLs.
- **Interactive Interface:** Simple and user-friendly Streamlit interface.

## Technologies Used

- Python 3.12
- Streamlit
- Pandas
- Scikit-learn
- Joblib
- TLDExtract
- Pillow

## Machine Learning Model

| Component | Details |
|---|---|
| Algorithm | Random Forest Classifier |
| Dataset | PhiUSIIL Phishing URL Dataset |
| Features | 19 URL-based features |
| Data splitting | Domain-based train/test split |
| Test accuracy | Approximately 99.41% |

*Note: Accuracy represents performance on the prepared test dataset. Real-world performance may vary.*

## Project Structure

```text
phishing_website_detector/
│
├── app.py
├── features.py
├── url_features_v5.py
├── phishing_detector_model_v5_compressed.pkl
├── logo.png
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── config.toml
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/phishing-website-detector/phishing_website_detector.git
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

## How It Works

1. User enters a website URL or uploads a CSV file.
2. The application extracts URL-based features.
3. The trained machine learning model analyzes the extracted features.
4. The application predicts whether the URL is potentially phishing or legitimate.
5. The result and phishing probability are displayed.

## Limitations

- Predictions depend on patterns learned from the training dataset.
- New phishing techniques may not always be detected.
- Model predictions are indicators and should not be treated as absolute security guarantees.

## Future Improvements

- Expand the dataset with newer phishing URLs.
- Improve detection of previously unseen phishing techniques.
- Perform continuous model evaluation.
- Further improve real-world prediction reliability.

## Author

**Tayyba Faryad**

BSIT Student

## License

Developed for educational and academic purposes.
