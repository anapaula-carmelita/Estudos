#  File name: ocp_violation.py
#  Description: Open/Closed Principle (OCP) violation example - rigid conditional branching
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-13
#  Version: 1.0
#  License: Apache
#

from datetime import datetime, timezone
from typing import Any


class EventEnricherViolation:
    """Violação de OCP: cada nova regra exige modificar esta classe."""

    def enrich(self, event: dict[str, Any]) -> dict[str, Any]:
        enriched = dict(event)
        enriched["processed_at"] = datetime.now(timezone.utc).isoformat()

        # Toda regra nova obriga a adicionar mais um elif aqui dentro
        if enriched.get("type") == "payment" and float(enriched.get("amount", 0)) >= 1000.0:
            enriched["priority"] = "high"
            enriched["requires_audit"] = True
        elif enriched.get("type") == "login" and enriched.get("attempts", 0) >= 3:
            enriched["security_alert"] = True
        elif enriched.get("origin") == "BR":
            enriched["compliance"] = "LGPD"

        return enriched
