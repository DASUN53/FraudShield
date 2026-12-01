
import json
import csv
import io
from datetime import datetime

import boto3
import streamlit as st
import pandas as pd

from database import (
    initialize_database,
    save_transaction,
    get_transactions,
    clear_transactions,
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="FraudShield | Risk Intelligence",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

initialize_database()

if "history" not in st.session_state:
    st.session_state.history = get_transactions()

if "last_result" not in st.session_state:
    st.session_state.last_result = None

# ---------------- STYLING ----------------

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #e5e7eb;
}
.block-container {
    padding-top: 2rem;
}
[data-testid="stMetric"] {
    background: #17243a;
    border: 1px solid #263852;
    padding: 18px;
    border-radius: 14px;
}
[data-testid="stMetricValue"] {
    color: #ffffff;
}
div.stButton > button {
    border-radius: 9px;
    min-height: 43px;
    font-weight: 600;
}
.hero {
    background: linear-gradient(120deg, #172b4d, #123b55);
    border: 1px solid #285477;
    padding: 25px;
    border-radius: 16px;
    margin-bottom: 20px;
}
.small-label {
    color: #94a3b8;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- AWS CONFIG ----------------

PROFILE = "fraudshield-developer"
REGION = "ap-southeast-1"
FUNCTION = "fraudshield-assess-transaction"

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🛡️ FraudShield</h1>
    <h3>Financial Risk Intelligence Platform</h3>
    <p>Real-time transaction assessment powered by AWS Lambda</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🛡️ FraudShield")
    st.caption("CONTROL CENTER")
    st.divider()

    page = st.radio(
        "Navigation",
        ["Dashboard", "Assess Transaction", "Transaction History", "About"]
    )

    st.divider()
    st.markdown("**AWS Connection**")
    st.success("Lambda configured")
    st.caption(f"Region: {REGION}")
    st.caption(f"Function: {FUNCTION}")

    if st.button("Clear Transaction History"):
        clear_transactions()
        st.session_state.history = []
        st.session_state.last_result = None
        st.rerun()

# ---------------- HELPERS ----------------


def invoke_lambda(payload):
    if "aws" in st.secrets:
        session = boto3.Session(
            aws_access_key_id=st.secrets["aws"]["aws_access_key_id"],
            aws_secret_access_key=st.secrets["aws"]["aws_secret_access_key"],
            region_name=REGION
        )
    else:
        session = boto3.Session(
            profile_name=PROFILE,
            region_name=REGION
        )

    client = session.client("lambda")

    response = client.invoke(
        FunctionName=FUNCTION,
        InvocationType="RequestResponse",
        Payload=json.dumps(payload).encode("utf-8")
    )

    result = json.loads(response["Payload"].read())

    if response.get("FunctionError"):
        raise RuntimeError(str(result))

    if "error" in result:
        raise ValueError(result["error"])

    return result


def save_result(result):
    record = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "transaction_id": result["transaction_id"],
        "risk_score": result["risk_score"],
        "classification": result["classification"],
        "indicators": ", ".join(result["indicators"]),
        "action_taken": result["action_taken"],
        "payment_authorized": result["payment_authorized"]
    }

    save_transaction(result, record["time"])
    st.session_state.history = get_transactions()
    st.session_state.last_result = result


def show_result(result):
    score = result["risk_score"]
    classification = result["classification"]

    st.subheader("Risk Assessment Result")

    col1, col2, col3 = st.columns(3)

    col1.metric("Risk Score", f"{score}/100")
    col2.metric("Classification", classification)
    col3.metric("Indicators Detected", len(result["indicators"]))

    st.progress(score / 100)

    if classification == "BLOCK":
        st.error("🚨 HIGH RISK — BLOCK PENDING INVESTIGATION")
    elif classification == "HUMAN_REVIEW":
        st.warning("⚠️ MEDIUM RISK — HUMAN REVIEW REQUIRED")
    else:
        st.success("✅ LOW RISK — NO CONFIGURED INDICATORS DETECTED")

    st.markdown("#### Suspicious Indicators")

    if result["indicators"]:
        for item in result["indicators"]:
            st.write(f"🔴 {item}")
    else:
        st.write("No suspicious indicators detected.")

    st.info(result["explanation"])

    a, b = st.columns(2)
    a.metric("Action Taken", str(result["action_taken"]))
    b.metric("Payment Authorized", str(result["payment_authorized"]))


# ---------------- DASHBOARD PAGE ----------------

if page == "Dashboard":

    st.subheader("📊 Security Overview")

    history = st.session_state.history

    total = len(history)
    blocked = sum(x["classification"] == "BLOCK" for x in history)
    review = sum(x["classification"] == "HUMAN_REVIEW" for x in history)
    low = sum(x["classification"] == "LOW_RISK" for x in history)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Transactions Assessed", total)
    c2.metric("High Risk", blocked)
    c3.metric("Human Review", review)
    c4.metric("Low Risk", low)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("### Risk Distribution")

        if total:
            chart = pd.DataFrame({
                "Classification": ["BLOCK", "HUMAN_REVIEW", "LOW_RISK"],
                "Transactions": [blocked, review, low]
            }).set_index("Classification")

            st.bar_chart(chart)
        else:
            st.info("Assess transactions to populate the chart.")

    with right:
        st.markdown("### Risk Thresholds")
        st.error("70–100 | BLOCK")
        st.warning("40–69 | HUMAN REVIEW")
        st.success("0–39 | LOW RISK")

        st.caption(
            "Risk scores are calculated by the deterministic FraudShield engine."
        )

    st.divider()
    st.markdown("### Recent Transactions")

    if history:
        st.dataframe(
            pd.DataFrame(history).head(10),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No transactions assessed in this dashboard session yet.")

# ---------------- ASSESSMENT PAGE ----------------

elif page == "Assess Transaction":

    st.subheader("🔍 Transaction Risk Assessment")
    st.write("Enter transaction details or select a demo scenario.")

    scenario = st.selectbox(
        "Choose a demo scenario",
        ["Custom Transaction", "High Risk", "Low Risk", "Human Review"]
    )

    presets = {
        "High Risk": (9500.0, True, True, True),
        "Low Risk": (100.0, False, False, False),
        "Human Review": (1000.0, True, True, False),
        "Custom Transaction": (500.0, False, False, False)
    }

    default_amount, default_device, default_location, default_rapid = presets[scenario]

    with st.form("transaction_form"):

        transaction_id = st.text_input(
            "Transaction ID",
            value=f"TXN-{datetime.now().strftime('%H%M%S')}"
        )

        amount = st.number_input(
            "Transaction Amount",
            min_value=0.01,
            value=default_amount,
            step=100.0
        )

        st.markdown("#### Fraud Indicators")

        col1, col2, col3 = st.columns(3)

        new_device = col1.checkbox(
            "New Device",
            value=default_device
        )

        unusual_location = col2.checkbox(
            "Unusual Location",
            value=default_location
        )

        rapid_transactions = col3.checkbox(
            "Rapid Transactions",
            value=default_rapid
        )

        submitted = st.form_submit_button(
            "🚀 Analyze Transaction",
            use_container_width=True
        )

    if submitted:

        if not transaction_id.strip():
            st.error("Enter a valid transaction ID.")
        else:
            payload = {
                "transaction_id": transaction_id.strip(),
                "amount": amount,
                "new_device": new_device,
                "unusual_location": unusual_location,
                "rapid_transactions": rapid_transactions
            }

            with st.spinner("Analyzing transaction through AWS Lambda..."):
                try:
                    result = invoke_lambda(payload)
                    save_result(result)
                    st.success("Transaction assessment completed.")
                except Exception as exc:
                    st.error(f"Assessment failed: {exc}")

    if st.session_state.last_result:
        st.divider()
        show_result(st.session_state.last_result)

# ---------------- HISTORY PAGE ----------------

elif page == "Transaction History":

    st.subheader("📁 Transaction Investigation History")

    history = st.session_state.history

    if history:

        df = pd.DataFrame(history)

        search = st.text_input("Search Transaction ID")

        classification_filter = st.multiselect(
            "Filter by Classification",
            ["BLOCK", "HUMAN_REVIEW", "LOW_RISK"],
            default=["BLOCK", "HUMAN_REVIEW", "LOW_RISK"]
        )

        filtered = df[
            df["classification"].isin(classification_filter)
        ]

        if search:
            filtered = filtered[
                filtered["transaction_id"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download CSV Report",
            data=csv_data,
            file_name="fraudshield_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No transaction records available. Assess a transaction first.")

# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.subheader("ℹ️ About FraudShield")

    st.markdown("""
    FraudShield is a financial transaction risk assessment prototype.

    **Technology Stack**
    - Python
    - Streamlit
    - AWS Lambda
    - AWS IAM
    - Amazon CloudWatch

    **Risk Engine**
    - High transaction amount: +30
    - New device: +20
    - Unusual location: +25
    - Rapid transactions: +25

    **Safety**
    - Read-only risk assessment
    - No payment execution
    - No payment authorization
    - Human investigation for elevated risk

    **Prototype limitation**

    Transaction history is stored persistently in a local SQLite database.
    """)

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "FraudShield | Hackathon Prototype | AWS ap-southeast-1 | "
    "Risk assessment only — no payment execution"
)
