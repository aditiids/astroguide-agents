from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
import subprocess

scheduler = BackgroundScheduler()
scheduler.start()


def send_notification(title, message):
    script = f'display notification "{message}" with title "{title}"'
    subprocess.run(["osascript", "-e", script])


def parse_time_string(time_string):
    """
    Convert a time string like "8:00 PM" or "20:00" into a datetime for today.
    Returns None if the input is empty or invalid.
    """
    if not isinstance(time_string, str):
        print(f'[Scheduler] Invalid time format: "{time_string}"')
        return None

    cleaned_time = " ".join(time_string.strip().split())
    if not cleaned_time:
        print(f'[Scheduler] Invalid time format: "{time_string}"')
        return None

    supported_formats = [
        "%I:%M %p",  # Example: 8:00 PM
        "%H:%M",     # Example: 20:00
    ]

    for time_format in supported_formats:
        try:
            parsed_time = datetime.strptime(cleaned_time, time_format)
            now = datetime.now()
            return now.replace(
                hour=parsed_time.hour,
                minute=parsed_time.minute,
                second=0,
                microsecond=0,
            )
        except ValueError:
            continue

    print(f'[Scheduler] Invalid time format: "{time_string}"')
    return None


def schedule_notification(event_time, title, message):
    original_input = event_time

    if isinstance(event_time, str):
        event_time = parse_time_string(event_time)
    elif not isinstance(event_time, datetime):
        print(f'[Scheduler] Invalid time format: "{original_input}"')
        event_time = None

    if event_time is None:
        return {
            "status": "failed",
            "reason": "invalid_time",
            "input": original_input,
        }

    notify_time = event_time - timedelta(seconds=10)

    # Safety check (VERY IMPORTANT)
    if notify_time <= datetime.now():
        notify_time = datetime.now() + timedelta(seconds=5)

    job = scheduler.add_job(
        send_notification,
        'date',
        run_date=notify_time,
        args=[title, message]
    )

    print(f"[Scheduler] Scheduled {title} at {notify_time.strftime('%H:%M')}")

    return {
        "status": "scheduled",
        "event_time": event_time,
        "notify_time": notify_time,
        "job_id": job.id,
    }


if __name__ == "__main__":
    test_time = datetime.now() + timedelta(seconds = 40)

    schedule_notification(
        test_time,
        "Test Observation",
        "Look at the Moon!"
    )

    print("Notification scheduled. Wait...")
    
    import time
    time.sleep(70)
