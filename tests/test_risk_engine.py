
import unittest

from fraud_engine.risk_engine import (
    assess_transaction,
    classify_risk,
    mask_account,
)


class FraudShieldRiskEngineTests(unittest.TestCase):

    def make_transaction(self, **overrides):
        transaction = {
            "transaction_id": "TXN-1001",
            "amount": 100,
            "new_device": False,
            "unusual_location": False,
            "rapid_transactions": False,
        }
        transaction.update(overrides)
        return transaction

    def test_low_risk_transaction(self):
        result = assess_transaction(self.make_transaction())
        self.assertEqual(result.risk_score, 0)
        self.assertEqual(result.classification, "LOW_RISK")

    def test_human_review_transaction(self):
        result = assess_transaction(
            self.make_transaction(new_device=True, unusual_location=True)
        )
        self.assertEqual(result.risk_score, 45)
        self.assertEqual(result.classification, "HUMAN_REVIEW")

    def test_block_transaction(self):
        result = assess_transaction(
            self.make_transaction(
                amount=6000,
                new_device=True,
                unusual_location=True,
            )
        )
        self.assertEqual(result.risk_score, 75)
        self.assertEqual(result.classification, "BLOCK")

    def test_score_boundaries(self):
        self.assertEqual(classify_risk(39), "LOW_RISK")
        self.assertEqual(classify_risk(40), "HUMAN_REVIEW")
        self.assertEqual(classify_risk(69), "HUMAN_REVIEW")
        self.assertEqual(classify_risk(70), "BLOCK")

    def test_invalid_amount_rejected(self):
        with self.assertRaises(ValueError):
            assess_transaction(self.make_transaction(amount=-100))

    def test_missing_transaction_id_rejected(self):
        with self.assertRaises(ValueError):
            assess_transaction(self.make_transaction(transaction_id=""))

    def test_account_number_masked(self):
        self.assertEqual(mask_account("123456789012"), "****9012")

    def test_boolean_amount_rejected(self):
        with self.assertRaises(ValueError):
            assess_transaction(self.make_transaction(amount=True))


if __name__ == "__main__":
    unittest.main()
