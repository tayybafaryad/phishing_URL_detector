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
    page_title="Phishing Website Detector",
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
.hero {
    padding: 1.5rem 1.8rem;
    border-radius: 14px;
    background: linear-gradient(135deg, #1f6feb 0%, #6f42c1 100%);
    color: white;
    margin-bottom: 1rem;
}
.hero h1 {
    margin: 0;
    font-size: 2rem;
}
.hero p {
    margin: .3rem 0 0 0;
    opacity: .9;
}
.result-box {
    padding: 1.2rem 1.4rem;
    border-radius: 12px;
    margin-top: .8rem;
    font-size: 1.15rem;
}
.safe {
    background: #12361f;
    border: 1px solid #2ea043;
}
.danger {
    background: #3d1418;
    border: 1px solid #f85149;
}
.warn {
    background: #3b2f10;
    border: 1px solid #d29922;
}
</style>
""", unsafe_allow_html=True)


# ---------- Hero Section ----------
col1, col2 = st.columns([1, 10], vertical_alignment="center")

with col1:
    if os.path.exists(logo_path):
        st.image(logo_path, width=75)
    else:
        st.write("🛡️")

with col2:
    st.markdown("""
    <div class="hero">
        <h1>Phishing Website Detector</h1>
        <p>Check a URL using Machine Learning and find out whether it is safe or phishing.</p>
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
        feats = pd.DataFrame([extracted_features])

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
            f'⚠️ This website is classified as <b>Phishing</b>. '
            f'Phishing probability: <b>{pct}%</b></div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f'<div class="result-box safe">'
            f'✅ This website is classified as <b>Legitimate</b>. '
            f'Phishing probability: <b>{pct}%</b></div>',
            unsafe_allow_html=True
        )

    st.progress(min(max(prob, 0.0), 1.0))


# ---------- Sidebar ----------
with st.sidebar:

    st.header("ℹ️ Project Info")

    st.write("**Phishing Website Detection**")
    st.write("Superior University, Lahore")

    st.divider()

    if DEMO_MODE:
        st.warning(
            "Demo mode: Trained model file was not found. "
            "Sample rule-based results are being shown."
        )
    else:
        st.success("Trained ML model loaded ✅")

    st.divider()

    st.caption(
        "The system analyses URL features and attempts to retrieve webpage information."
    )


# ---------- History ----------
if "history" not in st.session_state:
    st.session_state.history = []


# ---------- Tabs ----------
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 URL Check",
    "📂 Bulk Check (CSV)",
    "🕘 History",
    "📖 About"
])


# ---------- Tab 1: URL Check ----------
with tab1:

    url = st.text_input(
        "Enter a URL",
        placeholder="https://example.com/login"
    )

    c1, c2 = st.columns([1, 5])

    check = c1.button("Check", type="primary")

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
                        st.error(f"Unable to analyze this URL: {e}")
                        st.stop()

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

    st.subheader("How does this system work?")

    st.markdown("""
    1. The user enters a website URL.
    2. The system extracts 19 URL-based features.
    3. The extracted features are processed by the trained machine learning pipeline.
    4. A trained Random Forest model analyses the URL features.
    5. The system predicts whether the website is phishing or legitimate.
    6. The result is displayed with a phishing probability percentage.
    """)

    st.subheader("Technologies")

    st.markdown("""
    - Python
    - Pandas
    - Scikit-learn
    - Random Forest
    - Streamlit
    - BeautifulSoup
    - Joblib
    - GitHub
    """)
