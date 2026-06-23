from datetime import datetime
from uuid import uuid4, UUID
from typing import Optional
from sqlalchemy import String, Text, Integer, DateTime, ForeignKey, Index, CheckConstraint, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


class AgentOutput(Base):
    __tablename__ = "agent_outputs"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    startup_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="CASCADE"), nullable=False, index=True)
    agent_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    content: Mapped[dict] = mapped_column(JSONB, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1)
    status: Mapped[str] = mapped_column(String(50), default="pending", nullable=False, index=True)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default="now()")
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default="now()", onupdate="now()")

    __table_args__ = (
        CheckConstraint("agent_type IN ('ceo', 'market', 'product', 'business', 'marketing', 'technical')", name="check_agent_type"),
        CheckConstraint("status IN ('pending', 'processing', 'completed', 'failed')", name="check_agent_status"),
        UniqueConstraint("startup_id", "agent_type", "version", name="unique_agent_output_version"),
    )

    startup: Mapped["Startup"] = relationship(back_populates="agent_outputs")
