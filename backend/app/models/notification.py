
from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime, timezone
from enum import Enum

class NotificationStatus(str, Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    DELIVERED = "DELIVERED"
    FAILED = "FAILED"


class Notification(BaseModel):
    notificationId: str = Field(
        default_factory=lambda: str(uuid4())
    )

    userId: str
    channel: str
    message: str

    status: NotificationStatus = NotificationStatus.PENDING
    retryCount: int = 0

    createdAt: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
