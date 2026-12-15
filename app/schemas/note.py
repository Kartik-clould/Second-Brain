
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


# Schema for creating a new note
class NoteCreate(BaseModel):
    title: str
    content: str


# Schema for updating an existing note
class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None


# Schema for returning note information
class NoteResponse(BaseModel):
    id: UUID
    title: str
    content: str
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
