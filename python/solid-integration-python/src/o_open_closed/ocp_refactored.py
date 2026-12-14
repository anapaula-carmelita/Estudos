#  File name: ocp_refactored.py
#  Description: Open/Closed Principle (OCP) refactored with Clean Architecture layers
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-13
#  Version: 1.0
#  License: Apache
#

from abc import ABC, abstractmethod
from datetime import datetime, timezone
from typing import Any


# --- Camada de Aplicação: Contratos (Interfaces) ---
class EnrichmentRule(ABC):
    @abstractmethod
    def supports(self, event: dict[str, Any]) -> bool:
        """Indica se a regra deve ser aplicada ao evento."""

    @abstractmethod
    def apply(self, event: dict[str, Any]) -> dict[str, Any]:
        """Aplica o enriquecimento sem mutar o dicionário original."""


class EventRepository(ABC):
    @abstractmethod
    def save(self, event: dict[str, Any]) -> None:
        """Persiste o evento processado."""


# --- Camada de Aplicação: Regras e Caso de Uso (Fechados para modificação) ---
class EventEnricher:
    def __init__(self, rules: list[EnrichmentRule]) -> None:
        self._rules = rules

    def enrich(self, event: dict[str, Any]) -> dict[str, Any]:
        enriched = dict(event)
        for rule in self._rules:
            if rule.supports(enriched):
                enriched = rule.apply(enriched)
        return enriched


class EventPipeline:
    """Use Case orquestrador protegido contra mudanças nas regras de detalhe."""

    def __init__(self, enricher: EventEnricher, repository: EventRepository) -> None:
        self._enricher = enricher
        self._repository = repository

    def execute(self, raw_event: dict[str, Any]) -> dict[str, Any]:
        enriched_event = self._enricher.enrich(raw_event)
        self._repository.save(enriched_event)
        return enriched_event


# --- Camada de Extensões / Adaptadores (Abertos para extensão) ---
class TimestampRule(EnrichmentRule):
    def supports(self, event: dict[str, Any]) -> bool:
        return "processed_at" not in event

    def apply(self, event: dict[str, Any]) -> dict[str, Any]:
        updated = dict(event)
        updated["processed_at"] = datetime.now(timezone.utc).isoformat()
        return updated


class HighValuePaymentRule(EnrichmentRule):
    def __init__(self, threshold: float = 1000.0) -> None:
        self._threshold = threshold

    def supports(self, event: dict[str, Any]) -> bool:
        return (
            event.get("type") == "payment"
            and float(event.get("amount", 0)) >= self._threshold
        )

    def apply(self, event: dict[str, Any]) -> dict[str, Any]:
        updated = dict(event)
        updated["priority"] = "high"
        updated["requires_audit"] = True
        return updated


class SuspiciousLoginRule(EnrichmentRule):
    def __init__(self, max_attempts: int = 3) -> None:
        self._max_attempts = max_attempts

    def supports(self, event: dict[str, Any]) -> bool:
        return (
            event.get("type") == "login"
            and int(event.get("attempts", 0)) >= self._max_attempts
        )

    def apply(self, event: dict[str, Any]) -> dict[str, Any]:
        updated = dict(event)
        updated["security_alert"] = True
        return updated


class InMemoryEventStore(EventRepository):
    def __init__(self) -> None:
        self.saved_events: list[dict[str, Any]] = []

    def save(self, event: dict[str, Any]) -> None:
        self.saved_events.append(dict(event))

