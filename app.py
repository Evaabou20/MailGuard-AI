
import streamlit as st
import joblib
import re
from pathlib import Path
from assistant import get_response
from report import generate_report
from datetime import datetime
import pandas as pd
import plotly.express as px
from explainability import explain_prediction

# PAGE CONFIGURATION
st.set_page_config(
    page_title="MailGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# CUSTOM CYBERSECURITY THEME
st.markdown("""
<style>
.stApp {
    background-color: #080e1c;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background-color: #101a2e;
    border-right: 1px solid #23334d;
}

[data-testid="stHeader"] {
    background-color: #080e1c;
}

h1, h2, h3 {
    color: #f1f5f9 !important;
}

[data-testid="stMetric"] {
    background-color: #111c30;
    border: 1px solid #23334d;
    padding: 20px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: #38bdf8;
}

.stTextInput input, .stTextArea textarea {
    background-color: #111c30;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 10px;
}

.stButton > button {
    background: linear-gradient(90deg, #0369a1, #0891b2);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #0284c7;
    color: white;
    box-shadow: 0 0 15px #0284c755;
}

.hero {
    background: linear-gradient(120deg, #111c30, #102b45);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #23334d;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    margin: 0;
}

.hero p {
    color: #94a3b8;
    font-size: 16px;
}

.status {
    color: #2dd4bf;
    font-size: 13px;
    letter-spacing: 2px;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# INITIALIZE SCAN HISTORY
if "scan_history" not in st.session_state:
    st.session_state.scan_history = []

# LOAD AI MODEL
@st.cache_resource
def load_model():
    return joblib.load(
        Path(__file__).parent / "model.pkl"
    )

model = load_model()

# SIDEBAR
with st.sidebar:
    st.title("🛡️ MailGuard")
    st.caption("AI SECURITY SYSTEM")

    st.divider()

    st.success("● AI Engine Online")

    st.subheader("Model Performance")
    st.metric("Test Accuracy", "96.30%")
    st.metric("Weighted F1-Score", "96%")

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - Python
    - Streamlit
    - Scikit-learn
    - NLP
    - TF-IDF
    - Logistic Regression
    """)

    st.divider()

    st.subheader("Developer")
    st.write("Eva Abou Harb")
    st.caption("AI & Robotics")

    st.info(
        "Predictions are not guarantees of email safety."
    )


# MAIN HEADER
st.markdown("""
<div class="hero">
    <div class="status">● SYSTEM OPERATIONAL</div>
    <h1>🛡️ MailGuard AI</h1>
    <p>Intelligent Email Threat Detection System</p>
</div>
""", unsafe_allow_html=True)


# DASHBOARD METRICS
col1, col2, col3 = st.columns(3)

col1.metric("Model Accuracy", "96.30%")
col2.metric("Dataset Emails", "5,171")
col3.metric("AI Engine", "Active")

st.divider()


# EMAIL SCANNER
st.subheader("🔍 Email Threat Scanner")

st.caption(
    "Enter an email below to analyze potential security threats."
)

with st.form("email_scanner"):

    subject = st.text_input(
        "Email Subject",
        placeholder="Enter email subject..."
    )

    email = st.text_area(
        "Email Content",
        placeholder="Paste the email you want to investigate...",
        height=230
    )

    scan = st.form_submit_button(
        "🔍 Scan for Threats",
        use_container_width=True
    )


# ANALYSIS
if scan:

    if not email.strip():
        st.warning("Please enter an email to analyze.")

    else:

        full_email = f"Subject: {subject}\n{email}"

        prediction = model.predict([full_email])[0]
        probabilities = model.predict_proba([full_email])[0]

        confidence = float(max(probabilities) * 100)
        spam_probability = float(probabilities[1] * 100)

        # SAVE SCAN TO HISTORY
        st.session_state.scan_history.append({
            "Date": datetime.now().strftime("%Y-%m-%d"),
            "Time": datetime.now().strftime("%I:%M:%S %p"),
            "Classification": (
                "Spam" if prediction == 1
                else "Likely Legitimate"
            ),
            "Confidence": round(confidence, 2),
            "Spam Probability": round(spam_probability, 2)
        })

        explanation = explain_prediction(model, full_email)

        st.session_state["last_analysis"] = {
            "prediction": int(prediction),
            "confidence": confidence,
            "spam_probability": spam_probability,
            "spam_words": explanation["spam_words"],
            "legitimate_words": explanation["legitimate_words"]
        }

        st.divider()
        st.subheader("📊 Threat Analysis Report")

        left, right = st.columns([1, 1])

        with left:

            if prediction == 1:
                st.error("🚨 SPAM DETECTED")
                gauge_color = "#fb7185"
            else:
                st.success("🛡️ LIKELY LEGITIMATE")
                gauge_color = "#2dd4bf"

            st.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )

            st.metric(
                "Spam Probability",
                f"{spam_probability:.2f}%"
            )

        with right:

            circumference = 2 * 3.14159265 * 85
            progress = circumference * spam_probability / 100

            st.image(f"""
            <svg xmlns="http://www.w3.org/2000/svg"
                 width="230" height="230"
                 viewBox="0 0 220 220">

                <circle cx="110" cy="110" r="85"
                    fill="none"
                    stroke="#23334d"
                    stroke-width="15"/>

                <circle cx="110" cy="110" r="85"
                    fill="none"
                    stroke="{gauge_color}"
                    stroke-width="15"
                    stroke-dasharray="{progress} {circumference}"
                    stroke-linecap="round"
                    transform="rotate(-90 110 110)"/>

                <text x="110" y="105"
                    text-anchor="middle"
                    fill="#f1f5f9"
                    font-size="30"
                    font-weight="bold">
                    {spam_probability:.1f}%
                </text>

                <text x="110" y="130"
                    text-anchor="middle"
                    fill="#94a3b8"
                    font-size="13">
                    SPAM PROBABILITY
                </text>

            </svg>
            """.strip(), width=230)

        st.divider()

        # SECURITY INDICATORS
        st.subheader("⚠️ Security Indicators")

        warnings = []

        patterns = {
            "Urgent or threatening language":
                r"\b(urgent|immediately|suspended|act now)\b",

            "Sensitive information mentioned":
                r"\b(password|credit card|social security|pin)\b",

            "Financial or reward-related language":
                r"\b(winner|free prize|claim|lottery|reward)\b",

            "Contains an external link":
                r"https?://|www\.",

            "Account verification language":
                r"\b(verify|confirm|validate)\b.*\b(account|identity)\b",

            "Payment-related language":
                r"\b(wire transfer|gift card|bitcoin|payment required)\b"
        }

        for description, pattern in patterns.items():
            if re.search(pattern, full_email, re.IGNORECASE):
                warnings.append(description)

        st.metric("Warning Indicators", len(warnings))

        if warnings:
            for warning in warnings:
                st.warning("⚠️ " + warning)
        else:
            st.info("No predefined warning indicators found.")

        st.divider()

        # EXPLAINABLE AI
        st.subheader("🧠 Explainable AI")

        st.caption(
            "Discover which words and phrases influenced "
            "the model's prediction."
        )

        spam_col, legit_col = st.columns(2)

        with spam_col:
            st.markdown("#### 🔴 Spam Contributions")

            if explanation["spam_words"]:
                spam_data = {
                    word: score
                    for word, score in explanation["spam_words"]
                }

                st.bar_chart(
                    spam_data,
                    horizontal=True,
                    color="#fb7185"
                )
            else:
                st.info("No positive spam contributions found.")

        with legit_col:
            st.markdown("#### 🟢 Legitimate Contributions")

            if explanation["legitimate_words"]:
                legit_data = {
                    word: abs(score)
                    for word, score in explanation["legitimate_words"]
                }

                st.bar_chart(
                    legit_data,
                    horizontal=True,
                    color="#2dd4bf"
                )
            else:
                st.info("No legitimate contributions found.")

        st.caption(
            "Contribution scores represent influence on the "
            "model's log-odds, not individual probabilities."
        )

        st.divider()

        # RECOMMENDATIONS
        st.subheader("🛡️ Recommended Action")

        if prediction == 1 or warnings:
            st.markdown("""
            - Avoid clicking unexpected links.
            - Do not share sensitive information.
            - Verify the sender independently.
            - Report suspicious emails when appropriate.
            """)
        else:
            st.success(
                "The email appears legitimate. "
                "Always verify unexpected requests."
            )

        st.caption(
            "Keyword indicators are heuristic warnings, "
            "not confirmed phishing threats. Model probabilities "
            "are estimates, not verified real-world risk levels."
        )

        # DOWNLOADABLE PDF REPORT
        st.divider()

        st.subheader("📄 Download Security Report")

        st.caption(
            "Download a PDF containing your email analysis, "
            "security indicators, and Explainable AI findings."
        )

        pdf_report = generate_report(
            subject=subject,
            prediction=prediction,
            confidence=confidence,
            spam_probability=spam_probability,
            indicators=warnings,
            spam_features=[
                word for word, score in explanation["spam_words"]
            ],
            legitimate_features=[
                word for word, score in explanation["legitimate_words"]
            ]
        )

        st.download_button(
            label="📥 Download Security Report (PDF)",
            data=pdf_report,
            file_name="MailGuard_AI_Security_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
            on_click="ignore"
        )

# EMAIL SCAN HISTORY
st.divider()

st.subheader("🕒 Email Scan History")

if st.session_state.scan_history:

    history_df = pd.DataFrame(
        st.session_state.scan_history
    )

    total_scans = len(history_df)

    spam_count = (
        history_df["Classification"] == "Spam"
    ).sum()

    legitimate_count = (
        history_df["Classification"] == "Likely Legitimate"
    ).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Scans", total_scans)
    col2.metric("Spam Detected", spam_count)
    col3.metric("Likely Legitimate", legitimate_count)

    st.dataframe(
        history_df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    if st.button("🗑️ Clear Scan History"):
        st.session_state.scan_history = []
        st.rerun()

else:
    st.info("No email scans recorded yet.")

st.caption(
    "Scan history is stored temporarily during "
    "your current session. Email content is not saved "
    "in the scan history."
)

# SECURITY ANALYTICS DASHBOARD
st.divider()

st.subheader("📈 Security Analytics Dashboard")

if st.session_state.scan_history:

    analytics_df = pd.DataFrame(
        st.session_state.scan_history
    )

    average_confidence = analytics_df["Confidence"].mean()

    spam_rate = (
        analytics_df["Classification"] == "Spam"
    ).mean() * 100

    average_spam_probability = (
        analytics_df["Spam Probability"].mean()
    )

    a1, a2, a3 = st.columns(3)

    a1.metric(
        "Average Confidence",
        f"{average_confidence:.2f}%"
    )

    a2.metric(
        "Spam Detection Rate",
        f"{spam_rate:.2f}%"
    )

    a3.metric(
        "Average Spam Probability",
        f"{average_spam_probability:.2f}%"
    )

    # EMAIL CLASSIFICATION DISTRIBUTION
    distribution = (
        analytics_df["Classification"]
        .value_counts()
        .reset_index()
    )

    distribution.columns = ["Classification", "Count"]

    fig_distribution = px.pie(
        distribution,
        names="Classification",
        values="Count",
        hole=0.55,
        title="Email Classification Distribution",
        color="Classification",
        color_discrete_map={
            "Spam": "#fb7185",
            "Likely Legitimate": "#34d399"
        }
    )

    fig_distribution.update_layout(
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220",
        font_color="#e2e8f0"
    )

    st.plotly_chart(
        fig_distribution,
        use_container_width=True
    )

    # MODEL CONFIDENCE TREND
    trend_df = analytics_df.copy()

    trend_df["Scan"] = range(1, len(trend_df) + 1)

    fig_trend = px.line(
        trend_df,
        x="Scan",
        y="Confidence",
        markers=True,
        title="Model Confidence Across Scans",
        hover_data=["Classification"],
        labels={
            "Scan": "Scan Number",
            "Confidence": "Model Confidence (%)"
        }
    )

    fig_trend.update_traces(
        line=dict(color="#38bdf8", width=3),
        marker=dict(size=9)
    )

    fig_trend.update_layout(
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220",
        font_color="#e2e8f0",
        yaxis_range=[0, 100],
        xaxis=dict(dtick=1),
        hovermode="x unified"
    )

    st.plotly_chart(
        fig_trend,
        use_container_width=True
    )

    st.caption(
        "Model confidence reflects prediction certainty, "
        "not verified classification accuracy."
    )

else:
    st.info("Scan emails to generate security analytics.")

# FOOTER
st.divider()

st.markdown("""
<div class="footer">
    MAILGUARD AI © 2026<br>
    Designed & Developed by Eva Abou Harb<br>
    Artificial Intelligence • NLP • Cybersecurity
</div>
""", unsafe_allow_html=True)

# CYBERSECURITY ASSISTANT
st.divider()

st.header("🤖 MailGuard AI Assistant")

st.caption(
    "Your personal cybersecurity assistant. "
    "Ask questions about spam, phishing, and email safety."
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm your MailGuard AI Assistant. How can I help you today?"
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask a cybersecurity question..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = get_response(
        prompt,
        st.session_state.get("last_analysis")
    )

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )