from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
from plyer import notification
import subprocess

scheduler = BackgroundScheduler()
scheduler.start()


def send_notification(title, message):
    script = f'display notification "{message}" with title "{title}"'
    subprocess.run(["osascript", "-e", script])


def schedule_notification(event_time, title, message):
    notify_time = event_time - timedelta(seconds=10)

    # Safety check (VERY IMPORTANT)
    if notify_time <= datetime.now():
        notify_time = datetime.now() + timedelta(seconds=5)

    scheduler.add_job(
        send_notification,
        'date',
        run_date=notify_time,
        args=[title, message]
    )

    return notify_time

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