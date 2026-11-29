import hashlib
import time


class DeliveryRegistry:
    def __init__(self, *, ttl_seconds: int = 3600) -> None:
        self.ttl_seconds = ttl_seconds
        self._seen: dict[str, float] = {}

    def claim(self, delivery_id: str) -> bool:
        now = time.monotonic()
        self._seen = {key: value for key, value in self._seen.items() if value > now}
        if delivery_id in self._seen:
            return False
        self._seen[delivery_id] = now + self.ttl_seconds
        return True


def webhook_task_id(delivery_id: str, repository: str, pull_request_number: int) -> str:
    raw = f"webhook:{delivery_id}:{repository}:{pull_request_number}".encode()
    return "webhook-" + hashlib.sha256(raw).hexdigest()[:32]
