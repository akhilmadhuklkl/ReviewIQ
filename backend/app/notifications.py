from dataclasses import dataclass
import re
from typing import Protocol


@dataclass(frozen=True)
class NotificationPreferences:
    email: bool = False
    slack: bool = False
    issue_linking: bool = True


@dataclass(frozen=True)
class Notification:
    channel: str
    subject: str
    body: str


class NotificationAdapter(Protocol):
    channel: str

    def send(self, notification: Notification) -> dict: ...


class DryRunAdapter:
    def __init__(self, channel: str) -> None:
        self.channel = channel

    def send(self, notification: Notification) -> dict:
        return {"status": "planned", "channel": self.channel, "subject": notification.subject}


def extract_issue_links(text: str) -> list[str]:
    return sorted(set(re.findall(r"(?<![\w-])(?:#|[A-Z][A-Z0-9]+-)(\d+)", text)))


def build_notifications(summary: str, repository: str, preferences: NotificationPreferences) -> list[Notification]:
    notifications: list[Notification] = []
    subject = f"ReviewIQ review completed: {repository}"
    if preferences.email:
        notifications.append(Notification("email", subject, summary))
    if preferences.slack:
        notifications.append(Notification("slack", subject, summary))
    return notifications


def deliver_notifications(notifications: list[Notification]) -> list[dict]:
    return [DryRunAdapter(item.channel).send(item) for item in notifications]
