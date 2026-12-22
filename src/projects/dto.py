from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProjectCreateSchema(BaseModel):
    name: str
    description: str


class ProjectUpdateSchema(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class ProjectResponseSchema(BaseModel):
    id: UUID
    name: str
    description: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
