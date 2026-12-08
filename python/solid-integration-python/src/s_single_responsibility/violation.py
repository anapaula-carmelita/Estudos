import json
from datetime import datetime, timezone
from typing import Any


class EventProcessor:
    """Viola o SRP ao acumular validação, enriquecimento, persistência e auditoria."""

    def __init__(self, storage: list[dict[str, Any]], audit_logs: list[str]) -> None:
        self.storage = storage
        self.audit_logs = audit_logs

    def process(self, raw_payload: str) -> dict[str, Any]:
        # 1. Parsing e validação de estrutura
        data = json.loads(raw_payload)
        if "event_id" not in data or "type" not in data:
            raise ValueError("Payload inválido: 'event_id' e 'type' são obrigatórios.")

        # 2. Enriquecimento / regra de negócio
        enriched_event = {
            **data,
            "processed_at": datetime.now(timezone.utc).isoformat(),
            "source_bus": "INTEGRATION-BUS",
        }

        # 3. Persistência
        self.storage.append(enriched_event)

        # 4. Formatação e registro de auditoria
        log_entry = f"[AUDIT] {enriched_event['processed_at']} | {enriched_event['type']} ({enriched_event['event_id']})"
        self.audit_logs.append(log_entry)

        return enriched_event
