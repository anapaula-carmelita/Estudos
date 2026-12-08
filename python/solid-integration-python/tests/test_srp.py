import json
import unittest

from src.s_single_responsibility.refactored import (
    AuditLogger,
    EventEnricher,
    EventPipeline,
    EventValidator,
    InMemoryEventStore,
)


class TestSingleResponsibility(unittest.TestCase):
    def test_validator_rejects_missing_required_fields(self) -> None:
        validator = EventValidator()
        payload = json.dumps({"event_id": "evt-001"})

        with self.assertRaises(ValueError) as context:
            validator.parse_and_validate(payload)

        self.assertIn("type", str(context.exception))

    def test_enricher_adds_metadata_without_mutating_original(self) -> None:
        enricher = EventEnricher(source_bus="BUS-TEST")
        original = {"event_id": "evt-001", "type": "ORDER_CREATED"}

        enriched = enricher.enrich(original)

        self.assertEqual(enriched["source_bus"], "BUS-TEST")
        self.assertIn("processed_at", enriched)
        self.assertNotIn("processed_at", original)

    def test_pipeline_coordinates_all_steps(self) -> None:
        store = InMemoryEventStore()
        logger = AuditLogger()
        pipeline = EventPipeline(
            validator=EventValidator(),
            enricher=EventEnricher(),
            store=store,
            logger=logger,
        )

        payload = json.dumps({"event_id": "evt-100", "type": "PAYMENT_CONFIRMED"})
        result = pipeline.run(payload)

        self.assertEqual(len(store.records), 1)
        self.assertEqual(store.records[0]["event_id"], "evt-100")
        self.assertEqual(len(logger.entries), 1)
        self.assertIn("PAYMENT_CONFIRMED (evt-100)", logger.entries[0])
        self.assertEqual(result["type"], "PAYMENT_CONFIRMED")


if __name__ == "__main__":
    unittest.main()
