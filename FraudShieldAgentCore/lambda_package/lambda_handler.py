
from fraud_engine.risk_engine import assess_transaction


def lambda_handler(event, context):
    """
    Read-only FraudShield investigation tool.

    Accepts transaction data, calculates risk using deterministic
    Python rules, and returns a JSON-compatible result.

    This function never approves, transfers, or blocks money.
    """

    if not isinstance(event, dict):
        return {
            "error": "Invalid request: expected a transaction object.",
            "classification": "INVALID_INPUT",
        }

    try:
        result = assess_transaction(event)

        return {
            "transaction_id": result.transaction_id,
            "risk_score": result.risk_score,
            "classification": result.classification,
            "indicators": list(result.indicators),
            "explanation": result.explanation,
            "action_taken": False,
            "payment_authorized": False,
        }

    except (ValueError, TypeError) as exc:
        return {
            "error": str(exc),
            "classification": "INVALID_INPUT",
            "action_taken": False,
            "payment_authorized": False,
        }
