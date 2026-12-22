from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PromptRequestSchema(BaseModel):
    prompt: str
    project_id: UUID


class PromptUpdateSchema(BaseModel):
    prompt: Optional[str] = None
    project_id: Optional[UUID] = None


class PromptResponseSchema(BaseModel):
    id: UUID
    prompt: str
    created_at: datetime
    project_id: UUID
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
    