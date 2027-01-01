import os
from datetime import datetime
import requests

import joblib
import pandas as pd
import streamlit as st
from PIL import Image
from features import extract_features
from url_features_v5 import extract_url_features
from phiusiil_features import extract_phiusiil_features

logo_path = "logo.png"

page_icon = (
    Image.open(logo_path)
    if os.path.exists(logo_path)
    else "🛡️"
)

st.set_page_config(
    page_title="Phishing URL Detector",
    page_icon=page_icon,
    layout="wide"
)

# ---------- Google Sheets Logging ----------

def save_to_google_sheet(
    url,
    prediction="",
    probability="",
    status="Success",
    error=""
):
    try:
        config = st.secrets["google_sheets"]

        response = requests.post(
            config["web_app_url"],
            json={
                "token": config["secret_token"],
                "url": url,
                "prediction": prediction,
                "probability": probability,
                "status": status,
                "error": error
            },
            timeout=15
        )

        response.raise_for_status()
        result = response.json()

        if result.get("status") != "success":
            st.warning("Google Sheets record could not be saved.")

    except Exception as e:
        st.warning(f"Google Sheets logging failed: {e}")

# ---------- Styling ----------
st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #e5e7eb;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

.hero {
    padding: 2rem;
    border-radius: 18px;
    background: linear-gradient(120deg, #101f3d, #172554, #312e81);
    border: 1px solid #263b68;
    color: white;
    margin-bottom: 1.5rem;
    box-shadow: 0 8px 30px rgba(0,0,0,0.25);
}

.hero h1 {
    margin: 0;
    font-size: 2.4rem;
    font-weight: 750;
    letter-spacing: -1px;
}

.hero p {
    margin-top: .6rem;
    color: #bfdbfe;
    font-size: 1rem;
}

.result-box {
    padding: 1.3rem 1.5rem;
    border-radius: 14px;
    margin-top: 1rem;
    font-size: 1.1rem;
    font-weight: 500;
}

.safe {
    background: #082f2b;
    border: 1px solid #10b981;
    color: #a7f3d0;
}

.danger {
    background: #3b111d;
    border: 1px solid #ef4444;
    color: #fecaca;
}

.warn {
    background: #422006;
    border: 1px solid #f59e0b;
    color: #fde68a;
}

div[data-testid="stTextInput"] input {
    background: #111c30;
    color: white;
    border: 1px solid #334b70;
    border-radius: 10px;
    padding: 0.75rem;
}

.stButton > button {
    border-radius: 10px;
    border: 1px solid #2563eb;
    background: #1d4ed8;
    color: white;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #2563eb;
    border-color: #60a5fa;
    color: white;
}

.stTabs [data-baseweb="tab"] {
    color: #cbd5e1;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #60a5fa;
}

div[data-testid="stMetric"] {
    background: #111c30;
    border: 1px solid #263b68;
    padding: 1rem;
    border-radius: 12px;
}

section[data-testid="stSidebar"] {
    background: #0f172a;
    border-right: 1px solid #263b68;
}

</style>
""", unsafe_allow_html=True)

# ---------- Hero Section ----------
st.markdown("""
<div class="hero">
    <div style="font-size: 2.5rem; margin-bottom: 10px;">🛡️</div>
    <h1>Phishing URL Detector</h1>
    <p>
        Advanced Machine Learning Based URL Security Analysis
    </p>
    <p style="font-size: 0.9rem; color: #93c5fd;">
        Detect suspicious links • Identify phishing threats • Browse safely
    </p>
</div>
""", unsafe_allow_html=True)

# ---------- Load Model ----------
@st.cache_resource
def load_model():
    model_path = "phishing_detector_model.pkl"

    if os.path.exists(model_path):
        return joblib.load(model_path)

    return None


bundle = load_model()
DEMO_MODE = bundle is None



# ---------- Prediction Function ----------
def predict(url: str):

    if not DEMO_MODE:
        extracted_features = extract_phiusiil_features(url)

        webpage_status = extracted_features.pop(
            "_webpage_status", "Available"
        )

        feats = pd.DataFrame([extracted_features])
        feats.attrs["webpage_status"] = webpage_status

        X = feats.reindex(columns=bundle["feature_columns"])

        processed = bundle["preprocessor"].transform(X)
        model = bundle["model"]
        classes = list(bundle["classes"])

        phishing_index = classes.index(0)

        prob = float(model.predict_proba(processed)[0][phishing_index])
        is_phishing = prob >= 0.5

    else:
        feats = pd.DataFrame([extract_features(url)])
        f = feats.iloc[0]

        score = (
            0.30 * f.has_ip
            + 0.20 * f.has_suspicious_word
            + 0.15 * (f.num_at > 0)
            + 0.10 * (f.num_hyphens > 2)
            + 0.10 * (f.url_length > 75)
            + 0.10 * (f.num_subdomains > 2)
            + 0.05 * (1 - f.is_https)
        )

        prob = float(min(score, 0.99))
        is_phishing = prob >= 0.5

    return is_phishing, prob, feats




# ---------- Show Result ----------
def show_result(prob: float):

    pct = round(prob * 100, 1)

    if prob >= 0.5:

        st.markdown(
            f'<div class="result-box danger">'
            f'<div style="font-size:1.5rem;">🚨 Phishing Detected</div>'
            f'<div style="margin-top:8px;">This URL appears suspicious.</div>'
            f'<div style="margin-top:8px;">Phishing Probability: <b>{pct}%</b></div>'
            f'</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f'<div class="result-box safe">'
            f'<div style="font-size:1.5rem;">✅ No Phishing Detected</div>'
            f'<div style="margin-top:8px;">This URL appears legitimate.</div>'
            f'<div style="margin-top:8px;">Phishing Probability: <b>{pct}%</b></div>'
            f'</div>',
            unsafe_allow_html=True
        )

    st.progress(min(max(prob, 0.0), 1.0))


# ---------- Sidebar ----------
with st.sidebar:

    st.markdown("## 🛡️ Phishing URL Detector")
    st.caption("Cybersecurity Analysis System")

    st.divider()

    st.markdown("### 📌 Project Information")
    st.write("**University:** Superior University")
    st.write("**Location:** Lahore, Pakistan")
    st.write("**Model:** Random Forest Classifier")

    st.divider()

    st.markdown("### ⚙️ Model Status")

    if DEMO_MODE:
        st.warning(
            "Demo mode: Trained model file was not found. "
            "Sample rule-based results are being shown."
        )
    else:
        st.success("Trained ML model loaded ✅")

    st.divider()

    st.caption(
        "This system analyses URL features and attempts to retrieve webpage information."
    )
    st.caption("Stay Safe Online • Think Before You Click")

# ---------- History ----------
if "history" not in st.session_state:
    st.session_state.history = []


# ---------- Tabs ----------
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 URL Scanner",
    "📁 Bulk Analysis",
    "📊 Scan History",
    "ℹ️ About Project"
])


# ---------- Tab 1: URL Check ----------
with tab1:

    st.markdown("### 🔎 Scan a Website URL")
    st.caption("Enter a website link below to analyse its phishing risk.")

    url = st.text_input(
        "Website URL",
        placeholder="https://example.com/login",
        label_visibility="collapsed"
    )

    c1, c2 = st.columns([1, 5])

    check = c1.button(
        "🛡️ Analyse URL",
        type="primary",
        use_container_width=True
    )
    st.caption("Try an example:")

    ex1, ex2 = st.columns(2)

    if ex1.button("https://www.google.com"):
        url = "https://www.google.com"
        check = True

    if ex2.button("Suspicious Example"):
        url = "http://192.168.10.5/paypal-verify-login@secure.xyz"
        check = True

    if check:

        if not url.strip():

            st.warning("Please enter a URL first.")

        else:

            try:

                with st.spinner("Analysing website..."):

                    try:
                        is_ph, prob, feats = predict(url.strip())
                    except RuntimeError as e:
                        save_to_google_sheet(
                         url=url.strip(),
                          status="Error",
                           error=str(e)
                           )
                        st.markdown(
    f'<div class="result-box warn">⚠️ Unable to analyze this URL: {e}</div>',
    unsafe_allow_html=True
)
                        st.stop()

                website_status = feats.attrs.get(
                    "webpage_status", "Available"
                )

                if website_status != "Available":
                    st.warning(
                        f"Website could not be fetched: {website_status}. "
                        "Prediction is based on available URL features."
                    )

                show_result(prob)

                save_to_google_sheet(
                    url=url.strip(),
                    prediction="Phishing" if is_ph else "Legitimate",
                    probability=round(prob * 100, 1),
                    status="Success"
                  )

                st.session_state.history.append({
                    "Time": datetime.now().strftime("%H:%M:%S"),
                    "URL": url.strip(),
                    "Result": "Phishing" if is_ph else "Legitimate",
                    "Phishing Probability %": round(prob * 100, 1)
                })

                with st.expander("View URL Features"):

                    st.dataframe(
                        feats.T.rename(columns={0: "Value"}),
                        use_container_width=True
                    )

            except Exception as e:

                st.error("Unable to analyse this URL.")

                st.caption(f"Error details: {e}")


# ---------- Tab 2: Bulk CSV ----------
with tab2:

    st.write(
        "Upload a CSV file that has a column named **`url`**."
    )

    file = st.file_uploader(
        "CSV file",
        type=["csv"]
    )

    if file is not None:

        try:

            df = pd.read_csv(file)

            if "url" not in df.columns:

                st.error("The CSV must contain a 'url' column.")

            else:

                rows = []

                urls = df["url"].dropna().astype(str).head(500)

                progress = st.progress(0)

                for index, u in enumerate(urls):

                    try:

                        is_ph, prob, _ = predict(u)  
                        save_to_google_sheet( 
                            url=u,
                            prediction="Phishing" if is_ph else "Legitimate",
                            probability=round(prob * 100, 1),
                            status="Success"
                        )
                        rows.append({
                            "url": u,
                            "result": (
                                "Phishing" if is_ph else "Legitimate"
                            ),
                            "phishing_probability_%": round(prob * 100, 1)
                        })

                    except Exception as e:
                        save_to_google_sheet(
                              url=u,
                              status="Error",
                              error=str(e)
                            )

                        rows.append({
                            "url": u,
                            "result": "Error",
                            "phishing_probability_%": None
                        })

                    progress.progress(
                        (index + 1) / max(len(urls), 1)
                    )

                out = pd.DataFrame(rows)

                st.dataframe(
                    out,
                    use_container_width=True
                )

                m1, m2 = st.columns(2)

                m1.metric("Total URLs", len(out))

                m2.metric(
                    "Phishing Found",
                    int((out["result"] == "Phishing").sum())
                )

                st.download_button(
                    "Download Results",
                    out.to_csv(index=False),
                    "results.csv",
                    "text/csv"
                )

        except Exception as e:

            st.error("Unable to read the CSV file.")
            st.caption(f"Error details: {e}")


# ---------- Tab 3: History ----------
with tab3:

    if st.session_state.history:

        st.dataframe(
            pd.DataFrame(st.session_state.history),
            use_container_width=True
        )

        if st.button("Clear History"):

            st.session_state.history = []
            st.rerun()

    else:

        st.info("No URLs have been checked yet.")


# ---------- Tab 4: About ----------
with tab4:

    st.markdown("### 🛡️ About Phishing URL Detector")

    st.write(
        "Phishing URL Detector is a machine learning based "
        "cybersecurity application designed to identify potentially "
        "malicious and legitimate website URLs."
    )

    st.divider()

    st.markdown("### ⚙️ How It Works")

    steps = [
        ("01", "URL Input", "User enters a website URL."),
        ("02", "Feature Extraction", "The system extracts URL and webpage features."),
        ("03", "Data Processing", "Extracted features are processed through the trained pipeline."),
        ("04", "Machine Learning", "Random Forest model analyses the URL."),
        ("05", "Prediction", "The system displays the phishing probability and classification.")
    ]

    for number, title, description in steps:
        with st.container(border=True):
            st.markdown(f"**{number}  |  {title}**")
            st.caption(description)

    st.divider()

    st.markdown("### 💻 Technologies Used")

    st.markdown("""
    - Python
    - Pandas
    - Scikit-learn
    - Random Forest Classifier
    - Streamlit
    - BeautifulSoup
    - Joblib
    - GitHub
    """)

    st.divider()

    st.caption(
        "Phishing URL Detector | Superior University, Lahore"
    )
    st.caption("Stay Safe Online • Think Before You Click")