
from datetime import datetime
from typing import Optional, Any

from pydantic import BaseModel


class IncidentEvent(BaseModel):

    event_id: str
    source: str
    event_type: str
    timestamp: datetime

    platform: Optional[str] = None
    app_version: Optional[str] = None
    ios_version: Optional[str] = None
    device_model: Optional[str] = None

    error_code: Optional[str] = None
    error_message: Optional[str] = None

    session_id: Optional[str] = None
    content_id: Optional[str] = None

    raw_data: dict[str, Any]
