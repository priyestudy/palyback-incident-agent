# Responsibility: This class represents an incident. It doesn't investigate or retrieve anything.

from datetime import datetime, timezone
from pydantic import BaseModel, Field
from uuid import uuid4


class IncidentEvent(BaseModel):
    incident_id: str = Field(
        default_factory=lambda: str(uuid4())
    )
    platform: str
    player: str
    error_code: str
    description: str
    region: str
    app_version: str = "unknown"
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    raw_data: dict[str, Any]
    status: str = "REPORTED"