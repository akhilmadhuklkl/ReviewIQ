from app.queue_reliability import review_task_id, task_status_payload


def test_review_task_id_is_stable_and_changes_with_input() -> None:
    first = review_task_id("Acme/Demo", 7, "diff")
    assert first == review_task_id(" acme/demo ", 7, "diff")
    assert first != review_task_id("acme/demo", 8, "diff")


def test_failure_status_is_safe_and_does_not_expose_exception() -> None:
    payload = task_status_payload("task-1", "FAILURE", RuntimeError("secret token"))
    assert payload["result"] == {"status": "failed", "message": "Review task failed; retry or inspect worker logs."}
    assert "secret" not in str(payload)
