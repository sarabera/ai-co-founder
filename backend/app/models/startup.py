from datetime import datetime
from uuid import uuid4, UUID
from typing import Optional
from sqlalchemy import String, Text, DateTime, ForeignKey, Index, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


class Startup(Base):
    __tablename__ = "startups"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    idea: Mapped[str] = mapped_column(Text, nullable=False)
    vision: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    mission: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="idea", nullable=False, index=True)
    industry: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    target_market: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default="now()", index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default="now()", onupdate="now()")

    __table_args__ = (
        CheckConstraint("status IN ('idea', 'research', 'planning', 'development', 'launched')", name="check_startup_status"),
    )

    user: Mapped["User"] = relationship(back_populates="startups")
    conversations: Mapped[list["Conversation"]] = relationship(back_populates="startup", cascade="all, delete-orphan")
    agent_outputs: Mapped[list["AgentOutput"]] = relationship(back_populates="startup", cascade="all, delete-orphan")
    documents: Mapped[list["Document"]] = relationship(back_populates="startup", cascade="all, delete-orphan")
    score: Mapped[Optional["StartupScore"]] = relationship(back_populates="startup", uselist=False, cascade="all, delete-orphan")
    roadmap: Mapped[Optional["Roadmap"]] = relationship(back_populates="startup", uselist=False, cascade="all, delete-orphan")
