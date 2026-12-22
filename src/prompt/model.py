from src.utils.db import Base
import uuid
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Text, UUID, text
from sqlalchemy.sql import func


class Prompts_DocSummary(Base):
    __tablename__ = "prompts_docsummary"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    prompt = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False, index=True)
    is_active = Column(Boolean, nullable=False, default=True, server_default=text("true"))