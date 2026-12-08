import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class EventValidator:
    """Responsável exclusivamente por validar o formato e os campos obrigatórios."""

    REQUIRED_FIELDS = ("event_id", "type")

    def parse_and_validate(self, raw_payload: str) -> dict[str, Any]:
        data = json.loads(raw_payload)
        missing = [field for field in self.REQUIRED_FIELDS if field not in data]
        if missing:
            raise ValueError(f"Campos obrigatórios ausentes: {', '.join(missing)}")
        return data


class EventEnricher:
    """Responsável exclusivamente por adicionar metadados de roteamento ao evento."""

    def __init__(self, source_bus: str = "INTEGRATION-BUS") -> None:
        self.source_bus = source_bus

    def enrich(self, event: dict[str, Any]) -> dict[str, Any]:
        return {
            **event,
            "processed_at": datetime.now(timezone.utc).isoformat(),
            "source_bus": self.source_bus,
        }


@dataclass
class InMemoryEventStore:
    """Responsável exclusivamente por armazenar os eventos processados."""

    records: list[dict[str, Any]] = field(default_factory=list)

    def save(self, event: dict[str, Any]) -> None:
        self.records.append(event)


@dataclass
class AuditLogger:
    """Responsável exclusivamente por formatar e registrar trilhas de auditoria."""

    entries: list[str] = field(default_factory=list)

    def record(self, event: dict[str, Any]) -> None:
        entry = f"[AUDIT] {event['processed_at']} | {event['type']} ({event['event_id']})"
        self.entries.append(entry)


class EventPipeline:
    """Orquestra as etapas sem implementar os detalhes de cada uma."""

    def __init__(
        self,
        validator: EventValidator,
        enricher: EventEnricher,
        store: InMemoryEventStore,
        logger: AuditLogger,
    ) -> None:
        self.validator = validator
        self.enricher = enricher
        self.store = store
        self.logger = logger

    def run(self, raw_payload: str) -> dict[str, Any]:
        valid_data = self.validator.parse_and_validate(raw_payload)
        enriched = self.enricher.enrich(valid_data)
        self.store.save(enriched)
        self.logger.record(enriched)
        return enriched
