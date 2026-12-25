
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime, timezone


class NotificationEvent(BaseModel):
    eventType: str
    userId: str
    email: EmailStr
    message: str
    priority: str = "NORMAL"
    timestamp: Optional[datetime] = None
