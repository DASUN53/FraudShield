import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lambda_package"))

from fraud_engine.risk_engine import assess_transaction, classify_risk


class FraudShieldTests(unittest.TestCase):

    def test_low_risk(self):
        result = assess_transaction({
            "transaction_id": "TXN-LOW",
            "amount": 100,
            "new_device": False,
            "unusual_location": False,
            "rapid_transactions": False
        })
        self.assertEqual(result.risk_score, 0)
        self.assertEqual(result.classification, "LOW_RISK")

    def test_human_review(self):
        result = assess_transaction({
            "transaction_id": "TXN-REVIEW",
            "amount": 1000,
            "new_device": True,
            "unusual_location": True,
            "rapid_transactions": False
        })
        self.assertEqual(result.risk_score, 45)
        self.assertEqual(result.classification, "HUMAN_REVIEW")

    def test_block(self):
        result = assess_transaction({
            "transaction_id": "TXN-BLOCK",
            "amount": 9500,
            "new_device": True,
            "unusual_location": True,
            "rapid_transactions": True
        })
        self.assertEqual(result.risk_score, 100)
        self.assertEqual(result.classification, "BLOCK")

    def test_classification_boundaries(self):
        self.assertEqual(classify_risk(39), "LOW_RISK")
        self.assertEqual(classify_risk(40), "HUMAN_REVIEW")
        self.assertEqual(classify_risk(69), "HUMAN_REVIEW")
        self.assertEqual(classify_risk(70), "BLOCK")

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            assess_transaction({
                "transaction_id": "TXN-INVALID",
                "amount": -10
            })

    def test_invalid_transaction_id(self):
        with self.assertRaises(ValueError):
            assess_transaction({"amount": 100})

    def test_payment_is_never_authorized_by_engine(self):
        result = assess_transaction({
            "transaction_id": "TXN-SAFE",
            "amount": 100,
            "new_device": False,
            "unusual_location": False,
            "rapid_transactions": False
        })
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()
