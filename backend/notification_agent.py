from backend.notification import schedule_notification


def run_notification_agent(events):
    """
    Schedule notifications for a list of observation events.
    Returns a result list and keeps going even if one event fails.
    """
    results = []

    for event in events:
        if not isinstance(event, dict):
            print(f"[Notification Agent] Invalid event: {event}")
            results.append({
                "object": None,
                "status": "failed",
                "reason": "invalid_event",
            })
            continue

        event_time = event.get("time")
        object_name = event.get("object")

        if not event_time:
            print(f"[Notification Agent] Missing time for event: {event}")
            results.append({
                "object": object_name,
                "status": "failed",
                "reason": "missing_time",
            })
            continue

        if not object_name:
            print(f"[Notification Agent] Missing object for event: {event}")
            results.append({
                "object": None,
                "status": "failed",
                "reason": "missing_object",
            })
            continue

        title = f"Observation: {object_name}"
        message = f"Time to observe {object_name}"

        print(
            f"[Notification Agent] Scheduling {object_name} at {event_time}"
        )
        schedule_result = schedule_notification(event_time, title, message)
        schedule_status = None

        if isinstance(schedule_result, dict):
            schedule_status = schedule_result.get("status")

        if schedule_status == "scheduled":
            results.append({
                "object": object_name,
                "status": "scheduled",
                "notify_time": schedule_result.get("notify_time"),
                "job_id": schedule_result.get("job_id"),
            })
        elif schedule_status == "failed":
            print(
                f"[Notification Agent] Failed to schedule {object_name}: "
                f"{schedule_result.get('reason', 'unknown_error')}"
            )
            results.append({
                "object": object_name,
                "status": "failed",
                "reason": schedule_result.get("reason", "unknown_error"),
            })
        else:
            print(
                f"[Notification Agent] Failed to schedule {object_name}: "
                "unexpected scheduler response"
            )
            results.append({
                "object": object_name,
                "status": "failed",
                "reason": "unexpected_scheduler_error",
            })

    return results


if __name__ == "__main__":
    test_events = [
        {"time": "20:00", "object": "Moon"},
        {"time": "invalid", "object": "Jupiter"},
    ]

    results = run_notification_agent(test_events)

    print("\nNotification Agent Results:")
    for result in results:
        print(result)
