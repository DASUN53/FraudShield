from fraud_engine.risk_engine import assess_transaction


EXPECTED_GATEWAY_TOOL = "FraudShieldLambdaTarget___assess_transaction"


def validate_gateway_tool(context):
    """
    Validate the tool name when invoked through AgentCore Gateway.

    Direct Lambda invocations remain supported for testing.
    """

    if context is None:
        return

    client_context = getattr(context, "client_context", None)

    # Direct Lambda invocations normally have no client context.
    if client_context is None:
        return

    custom = getattr(client_context, "custom", None)

    if not isinstance(custom, dict):
        raise ValueError("Missing or invalid Gateway metadata.")

    tool_name = custom.get("bedrockAgentCoreToolName")

    if tool_name != EXPECTED_GATEWAY_TOOL:
        raise ValueError("Unauthorized or unknown Gateway tool.")


def lambda_handler(event, context):
    """
    Read-only FraudShield investigation tool.

    Calculates deterministic transaction risk.
    Never approves, transfers, or authorizes payments.
    """

    try:
        validate_gateway_tool(context)

        if not isinstance(event, dict):
            raise ValueError("Expected a transaction object.")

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
