#  File name: test_ocp.py
#  Description: Unit tests comparing OCP violation and refactored Clean Architecture solution
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-13
#  Version: 1.0
#  License: Apache
#

import unittest
from typing import Any
from ocp_violation import EventEnricherViolation
from ocp_refactored import (
    EnrichmentRule,
    EventEnricher,
    EventPipeline,
    HighValuePaymentRule,
    InMemoryEventStore,
    SuspiciousLoginRule,
    TimestampRule,
)


class LgpdComplianceRule(EnrichmentRule):
    """Nova regra plugada externamente sem alterar EventEnricher ou EventPipeline."""

    def supports(self, event: dict[str, Any]) -> bool:
        return event.get("origin") == "BR"

    def apply(self, event: dict[str, Any]) -> dict[str, Any]:
        updated = dict(event)
        updated["compliance"] = "LGPD"
        return updated


class TestOpenClosedPrinciple(unittest.TestCase):
    def test_violation_enriches_payment_and_login(self):
        enricher = EventEnricherViolation()
        payment = enricher.enrich({"type": "payment", "amount": 1500.0})
        login = enricher.enrich({"type": "login", "attempts": 4})

        self.assertEqual(payment["priority"], "high")
        self.assertTrue(login["security_alert"])

    def test_refactored_pipeline_executes_injected_rules(self):
        repo = InMemoryEventStore()
        enricher = EventEnricher(
            rules=[TimestampRule(), HighValuePaymentRule(1000.0), SuspiciousLoginRule(3)]
        )
        pipeline = EventPipeline(enricher=enricher, repository=repo)

        result = pipeline.execute({"type": "payment", "amount": 2000.0})

        self.assertIn("processed_at", result)
        self.assertEqual(result["priority"], "high")
        self.assertEqual(len(repo.saved_events), 1)

    def test_refactored_pipeline_extends_without_modification(self):
        repo = InMemoryEventStore()
        enricher = EventEnricher(rules=[TimestampRule(), LgpdComplianceRule()])
        pipeline = EventPipeline(enricher=enricher, repository=repo)

        result = pipeline.execute({"type": "signup", "origin": "BR"})

        self.assertEqual(result["compliance"], "LGPD")
        self.assertIn("processed_at", result)


if __name__ == "__main__":
    unittest.main()
