from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ContentCreate(BaseModel):
    topic: str = Field(min_length=5, max_length=500)
    source_url: str | None = None


class ContentStatusUpdate(BaseModel):
    status: str = Field(pattern="^(idea|researched|scripted|media_pending|rendered|quality_checked|approved|scheduled|published|rejected|failed)$")


class ContentRead(BaseModel):
    id: int
    topic: str
    source_url: str | None
    status: str
    script: str | None
    caption: str | None
    media_url: str | None
    scheduled_for: datetime | None
    published_media_id: str | None
    error_message: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
