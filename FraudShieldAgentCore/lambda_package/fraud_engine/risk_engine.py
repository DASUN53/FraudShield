
from dataclasses import dataclass
from typing import Any
import re


@dataclass(frozen=True)
class RiskResult:
    transaction_id: str
    risk_score: int
    classification: str
    indicators: tuple[str, ...]
    explanation: str


def classify_risk(score: int) -> str:
    if not isinstance(score, int) or isinstance(score, bool):
        raise ValueError("Risk score must be an integer.")

    if not 0 <= score <= 100:
        raise ValueError("Risk score must be between 0 and 100.")

    if score >= 70:
        return "BLOCK"
    if score >= 40:
        return "HUMAN_REVIEW"
    return "LOW_RISK"


def mask_account(account: str) -> str:
    digits = re.sub(r"\D", "", account or "")
    return f"****{digits[-4:]}" if digits else "UNAVAILABLE"


def assess_transaction(transaction: dict[str, Any]) -> RiskResult:
    if not isinstance(transaction, dict):
        raise ValueError("Transaction must be a dictionary.")

    transaction_id = transaction.get("transaction_id")
    amount = transaction.get("amount")
    new_device = transaction.get("new_device", False)
    unusual_location = transaction.get("unusual_location", False)
    rapid_transactions = transaction.get("rapid_transactions", False)

    if not isinstance(transaction_id, str) or not transaction_id.strip():
        raise ValueError("A valid transaction_id is required.")

    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise ValueError("Transaction amount must be numeric.")

    if amount <= 0:
        raise ValueError("Transaction amount must be positive.")

    for field, value in (
        ("new_device", new_device),
        ("unusual_location", unusual_location),
        ("rapid_transactions", rapid_transactions),
    ):
        if not isinstance(value, bool):
            raise ValueError(f"{field} must be true or false.")

    score = 0
    indicators = []

    if amount >= 5000:
        score += 30
        indicators.append("High transaction amount")

    if new_device:
        score += 20
        indicators.append("Transaction from a new device")

    if unusual_location:
        score += 25
        indicators.append("Unusual transaction location")

    if rapid_transactions:
        score += 25
        indicators.append("Rapid repeated transactions")

    score = min(score, 100)
    classification = classify_risk(score)

    return RiskResult(
        transaction_id=transaction_id.strip(),
        risk_score=score,
        classification=classification,
        indicators=tuple(indicators),
        explanation=(
            "; ".join(indicators)
            if indicators
            else "No configured suspicious indicators detected."
        ),
    )
