
from app.models.notification import Notification

notification_history: list[Notification] = []


def save_notification(notification: Notification):
    notification_history.append(notification)


def get_all_notifications(
    user_id=None,
    status=None,
    channel=None
):
    results = notification_history.copy()

    if user_id:
        results = [
            n for n in results
            if n.userId == user_id
        ]

    if status:
        results = [
            n for n in results
            if n.status.value == status.upper()
        ]

    if channel:
        results = [
            n for n in results
            if n.channel == channel.lower()
        ]

    return results
