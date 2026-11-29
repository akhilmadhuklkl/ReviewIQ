from app.webhook_automation import DeliveryRegistry, webhook_task_id


def test_delivery_registry_is_idempotent() -> None:
    registry = DeliveryRegistry(ttl_seconds=60)
    assert registry.claim("delivery-1") is True
    assert registry.claim("delivery-1") is False
    assert registry.claim("delivery-2") is True


def test_webhook_task_id_is_stable() -> None:
    first = webhook_task_id("delivery", "acme/demo", 4)
    assert first == webhook_task_id("delivery", "acme/demo", 4)
    assert first != webhook_task_id("other", "acme/demo", 4)
