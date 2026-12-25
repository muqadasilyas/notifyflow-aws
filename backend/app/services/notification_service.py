
from app.models.notification import (
    Notification,
    NotificationStatus
)
from app.services.storage import save_notification

MAX_RETRIES = 3


def simulate_delivery(notification, attempt):
    """
    Temporary delivery simulation.
    [FAIL] in the message simulates permanent failure.
    [RETRY] simulates two temporary failures.
    """
    if "[FAIL]" in notification.message:
        return False

    if "[RETRY]" in notification.message and attempt < 3:
        return False

    return True


def process_notification(event, channels):
    results = []

    for channel in channels:

        notification = Notification(
            userId=event.userId,
            channel=channel,
            message=event.message
        )

        notification.status = NotificationStatus.PROCESSING

        for attempt in range(1, MAX_RETRIES + 1):

            success = simulate_delivery(notification, attempt)

            if success:
                notification.status = NotificationStatus.DELIVERED
                break

            if attempt < MAX_RETRIES:
                notification.retryCount += 1
            else:
                notification.status = NotificationStatus.FAILED

        save_notification(notification)
        results.append(notification)

    return results
