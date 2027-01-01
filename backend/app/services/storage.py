from app.database import table
from app.models.notification import Notification


def save_notification(notification: Notification):
    table.put_item(Item=notification.model_dump(mode="json"))


def get_all_notifications(user_id=None, status=None, channel=None):
    results = []
    scan_args = {}

    while True:
        response = table.scan(**scan_args)
        results.extend(response.get("Items", []))

        last_key = response.get("LastEvaluatedKey")
        if not last_key:
            break
        scan_args["ExclusiveStartKey"] = last_key

    if user_id:
        results = [n for n in results if n["userId"] == user_id]

    if status:
        results = [n for n in results if n["status"] == status.upper()]

    if channel:
        results = [n for n in results if n["channel"] == channel.lower()]

    return results