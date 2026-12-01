@'

\# FraudShield – Financial Protection Agent



\## Overview

FraudShield is an AI-assisted financial transaction risk assessment project built with AWS services. It evaluates simulated transactions, identifies suspicious indicators, calculates a deterministic risk score, and recommends a classification.



FraudShield is designed as a read-only investigation tool. It does not execute, approve, transfer, or authorize payments.



\## Problem

Financial fraud can involve unusually large transactions, unfamiliar devices, unusual locations, and rapid repeated transactions. FraudShield combines these indicators into a consistent risk assessment to support investigation.



\## Risk Classification



| Risk Score | Classification | Meaning |

|---|---|---|

| 0–39 | LOW\_RISK | No configured high-risk threshold reached |

| 40–69 | HUMAN\_REVIEW | Requires human investigation |

| 70–100 | BLOCK | High-risk transaction; requires investigation |



\## Risk Indicators



\- Transaction amount >= 5000: +30

\- New device: +20

\- Unusual location: +25

\- Rapid repeated transactions: +25



The score is capped at 100.



\## AWS Architecture



\- AWS Lambda – hosts the transaction risk assessment handler.

\- Amazon CloudWatch Logs – captures Lambda execution logs.

\- AWS IAM – controls access to the Lambda function.

\- Amazon Bedrock AgentCore Gateway and Harness – planned integration; not yet deployed.



Region: ap-southeast-1



Lambda function: fraudshield-assess-transaction



\## Example Results



| Transaction | Risk Score | Classification |

|---|---:|---|

| TXN-2001 | 100 | BLOCK |

| TXN-2002 | 0 | LOW\_RISK |

| TXN-2003 | 45 | HUMAN\_REVIEW |



All three deployed Lambda scenarios were tested successfully.



\## Safety and Security



\- The risk engine validates transaction inputs.

\- Invalid input is rejected.

\- Gateway tool metadata is validated when supplied.

\- The Lambda response always sets `action\_taken` to false.

\- The Lambda response always sets `payment\_authorized` to false.

\- No payment execution functionality is implemented.



\## Automated Tests



Run from the project root:



```powershell

python -m unittest discover -s tests -v

