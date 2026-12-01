# 🛡️ FraudShield – Financial Transaction Risk Intelligence

\<p align="center">
&#x20; \<strong>Intelligent Financial Protection Through Explainable Risk Assessment\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/AWS-Lambda-orange?logo=awslambda](https://img.shields.io/badge/AWS-Lambda-orange?logo=awslambda)" />
&#x20; \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python](https://img.shields.io/badge/Python-3.12-blue?logo=python)" />
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)" />
&#x20; \<img src="[https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)" />
&#x20; \<img src="[https://img.shields.io/badge/Region-ap--southeast--1-yellow](https://img.shields.io/badge/Region-ap--southeast--1-yellow)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Hackathon%20Prototype-success](https://img.shields.io/badge/Status-Hackathon%20Prototype-success)" />
\</p>

---

## 📌 Overview

**FraudShield** is an AWS-powered financial transaction risk assessment prototype designed to identify suspicious transaction activity through configurable risk scoring and explainable decision classifications.

It evaluates transaction attributes, calculates a risk score, identifies suspicious indicators, and provides actionable recommendations for further investigation through an interactive Streamlit dashboard.

The goal is to demonstrate how cloud-based services and explainable risk intelligence can support safer financial operations.

## ✨ Key Features

- 🔍 **Transaction Risk Assessment** – Evaluates transactions using configurable risk indicators.
- 🧠 **Explainable Risk Scoring** – Provides transparent scores and reasons behind each classification.
- 🚦 **Three-Level Risk Classification** – LOW_RISK, HUMAN_REVIEW, and BLOCK.
- ☁️ **AWS Lambda Integration** – Executes the risk assessment engine in AWS.
- 📊 **Interactive Dashboard** – Visualizes assessments and risk distributions using Streamlit.
- 💾 **Persistent Transaction History** – Stores assessment records locally using SQLite.
- 🔎 **Transaction Search & Filtering** – Find records by transaction ID and classification.
- 📥 **CSV Report Export** – Export filtered transaction history.
- 🧪 **Automated Testing** – Unit tests validate risk scoring and input handling.

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Transaction Input] --> B[Streamlit Dashboard]
    B --> C[AWS Lambda]
    C --> D[Fraud Risk Engine]
    D --> E[Risk Score Calculation]
    E --> F{Risk Classification}
    F -->|0-39| G[LOW_RISK]
    F -->|40-69| H[HUMAN_REVIEW]
    F -->|70-100| I[BLOCK]
    G --> J[Assessment Result]
    H --> J
    I --> J
    J --> B
    B --> K[(SQLite Database)]
    B --> L[CSV Report Export]
```

### AWS Services

| Service                  | Purpose                                |
| ------------------------ | -------------------------------------- |
| AWS Lambda               | Serverless transaction risk assessment |
| AWS IAM                  | Access control and permissions         |
| Amazon CloudWatch        | Lambda logs and monitoring             |
| Amazon Bedrock AgentCore | Planned managed-agent integration      |

**AWS Region:** `ap-southeast-1` (Singapore)

## ⚙️ Risk Assessment Engine

FraudShield currently evaluates four configurable risk indicators.

| Risk Indicator                    | Risk Points |
| --------------------------------- | ----------: |
| High transaction amount (≥ 5,000) |         +30 |
| New device                        |         +20 |
| Unusual location                  |         +25 |
| Rapid transactions                |         +25 |

The final score is capped at 100.

### Risk Classification

| Score  | Classification  | Recommended Handling           |
| ------ | --------------- | ------------------------------ |
| 0–39   | 🟢 LOW_RISK     | Normal processing review       |
| 40–69  | 🟡 HUMAN_REVIEW | Manual investigation           |
| 70–100 | 🔴 BLOCK        | Flag for further investigation |

### Example Assessment Results

| Transaction | Risk Score | Classification |
| ----------- | ---------: | -------------- |
| TXN-2001    |        100 | BLOCK          |
| TXN-2002    |          0 | LOW_RISK       |
| TXN-2003    |         45 | HUMAN_REVIEW   |

These are example test transactions, not live customer payment records.

## 🖥️ Interactive Dashboard

The Streamlit dashboard provides a central interface for transaction investigation.

### Dashboard Capabilities

- Overview of transaction assessments.
- Risk distribution visualization.
- Transaction assessment interface.
- Transaction investigation history.
- Classification-based filtering.
- Transaction ID search.
- CSV report downloads.
- About and project information.

### Dashboard Pages

| Page                | Description                               |
| ------------------- | ----------------------------------------- |
| Dashboard           | Overview and risk statistics              |
| Assess Transaction  | Submit a transaction for assessment       |
| Transaction History | Search, filter, and export assessments    |
| About               | Project information and safety boundaries |

## 🛠️ Technology Stack

| Technology        | Usage                                 |
| ----------------- | ------------------------------------- |
| Python 3.12       | Core application and risk engine      |
| AWS Lambda        | Serverless execution                  |
| AWS IAM           | Identity and access management        |
| Amazon CloudWatch | Logging and monitoring                |
| Streamlit         | Interactive dashboard                 |
| SQLite            | Local persistent storage              |
| Pandas            | Data processing and reporting         |
| Boto3             | AWS SDK for Python                    |
| Git & GitHub      | Version control and source management |

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- AWS CLI
- An AWS account
- Configured AWS CLI profile with permission to invoke the Lambda function
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/DASUN53/FraudShield.git
cd FraudShield/FraudShieldAgentCore
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS CLI

Configure your AWS credentials locally using a named profile:

```bash
aws configure --profile fraudshield-developer
```

Verify your identity:

```bash
aws sts get-caller-identity --profile fraudshield-developer
```

Never commit AWS credentials, secret keys, or local environment files to GitHub.

### 5. Configure the Dashboard

Verify the AWS profile, region, and Lambda function settings in `app.py`:

- AWS Profile: `fraudshield-developer`
- Region: `ap-southeast-1`
- Lambda Function: `fraudshield-assess-transaction`

Ensure the Lambda function is deployed and accessible to your configured AWS identity.

### 6. Run the Dashboard

```bash
python -m streamlit run app.py
```

Open:

```text
http://localhost:8501
```

### 7. Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## 📁 Project Structure

```text
FraudShield/
│
├── FraudShieldAgentCore/
│   │
│   ├── app.py
│   ├── database.py
│   ├── requirements.txt
│   ├── README.md
│   │
│   ├── tests/
│   │   └── test_risk_engine.py
│   │
│   ├── lambda_package/
│   │   └── lambda_handler.py
│   │
│   ├── app/
│   │   └── fraudshield/
│   │       ├── tools.json
│   │       ├── harness.yaml
│   │       └── system-prompt.md
│   │
│   └── agentcore/
│       ├── agentcore.json
│       └── aws-targets.json
│
└── fraud_engine/
    └── risk_engine.py
```

*Note: The exact repository structure may vary as development continues.*

## 🧪 Testing

The current automated test suite includes seven tests covering:

- Low-risk transaction assessment.
- Human-review transaction assessment.
- High-risk transaction assessment.
- Classification boundary conditions.
- Invalid transaction amount handling.
- Invalid transaction identifier handling.
- Risk engine result validation.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## 🔐 Security and Safety

FraudShield follows a read-only risk assessment design.

**Allowed operations**

- Analyze transaction attributes.
- Calculate risk scores.
- Identify suspicious indicators.
- Return risk classifications and explanations.

**Prohibited operations**

- Authorize payments.
- Transfer funds.
- Execute financial transactions.
- Modify customer financial accounts.

A BLOCK classification is a risk recommendation from the prototype. It does not itself block a real payment.

## 🗺️ Development Roadmap

- [x] Develop the Python risk assessment engine.
- [x] Deploy and test the AWS Lambda function.
- [x] Build the Streamlit dashboard.
- [x] Implement risk classification and explanations.
- [x] Add automated unit tests.
- [x] Add SQLite transaction history.
- [x] Add search, filtering, and CSV export.
- [x] Complete Amazon Bedrock AgentCore managed harness deployment.
- [x] Implement and validate explicit agent safety rules.
- [x] Perform at least five documented adversarial prompt tests.
- [x] Deploy a public dashboard demonstration.
- [x] Explore cloud-based persistent transaction storage.

## 🔮 Future Vision

FraudShield aims to evolve into an intelligent financial protection assistant using Amazon Bedrock managed agents.

Future capabilities may include:

- Natural-language fraud investigation.
- Explainable agent-assisted risk analysis.
- Explicit policy enforcement.
- Prompt-injection resistance.
- Human-in-the-loop investigation workflows.
- Cloud-based audit history.

## 👨‍💻 Author

**Project:** FraudShield
**Category:** Financial Security / AI / Cloud Computing
**Cloud Platform:** Amazon Web Services
**AWS Region:** ap-southeast-1

**GitHub Repository:**
[https://github.com/DASUN53/FraudShield](https://github.com/DASUN53/FraudShield)

---

## ⚠️ Disclaimer

FraudShield is a hackathon prototype intended for demonstration and educational purposes. It is not a production-grade fraud detection platform, payment authorization service, or substitute for regulated financial risk controls.

---

\<p align="center">
&#x20; \<strong>🛡️ FraudShield — Making Financial Transactions Safer Through Explainable Risk Intelligence.\</strong>
\</p>
