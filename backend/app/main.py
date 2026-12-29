from fastapi import FastAPI
from app.schemas.event import NotificationEvent
from app.services.router import route_event
from app.services.storage import (
    get_all_notifications,
    save_notification
)
from typing import Optional
from app.models.notification import NotificationStatus

from app.services.notification_service import process_notification
app = FastAPI(
    title="NotifyFlow API",
    description="Event-driven notification management platform",
    version="1.0.0"
)


@app.post("/api/v1/events")
def receive_event(event: NotificationEvent):

    channels = route_event(event.eventType)

    results = process_notification(
    event,
    channels,
    save_notification
)

    return {
        "message": "Event processed successfully",
        "event": event,
        "notificationChannels": channels,
        "results": results
    }


@app.get("/")
def home():
    return {
        "message": "Welcome to NotifyFlow API",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }



@app.get("/api/v1/notifications")
def get_notifications(
    user_id: Optional[str] = None,
    status: Optional[NotificationStatus] = None,
    channel: Optional[str] = None
):
    return {
        "message": "Notification history retrieved",
        "notifications": get_all_notifications(
            user_id=user_id,
            status=status.value if status else None,
            channel=channel
        )
    }

