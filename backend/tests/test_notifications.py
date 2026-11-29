from app.notifications import NotificationPreferences, build_notifications, deliver_notifications, extract_issue_links


def test_issue_links_are_deduplicated_and_sorted() -> None:
    assert extract_issue_links("Fixes #42 and REVIEW-7; also #42") == ["42", "7"]


def test_notifications_are_opt_in_and_dry_run() -> None:
    notifications = build_notifications("Review complete", "acme/demo", NotificationPreferences(email=True, slack=False))
    assert [item.channel for item in notifications] == ["email"]
    assert deliver_notifications(notifications)[0]["status"] == "planned"
