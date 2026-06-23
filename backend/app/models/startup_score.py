from datetime import datetime
from uuid import uuid4, UUID
from typing import Optional
from sqlalchemy import Integer, Text, DateTime, ForeignKey, Index, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base


class StartupScore(Base):
    __tablename__ = "startup_scores"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    startup_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    idea_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    market_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    competition_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    execution_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    investment_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    overall_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    analysis: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default="now()")
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default="now()", onupdate="now()")

    __table_args__ = (
        CheckConstraint("idea_score >= 0 AND idea_score <= 100", name="check_idea_score"),
        CheckConstraint("market_score >= 0 AND market_score <= 100", name="check_market_score"),
        CheckConstraint("competition_score >= 0 AND competition_score <= 100", name="check_competition_score"),
        CheckConstraint("execution_score >= 0 AND execution_score <= 100", name="check_execution_score"),
        CheckConstraint("investment_score >= 0 AND investment_score <= 100", name="check_investment_score"),
        CheckConstraint("overall_score >= 0 AND overall_score <= 100", name="check_overall_score"),
    )

    startup: Mapped["Startup"] = relationship(back_populates="score")
