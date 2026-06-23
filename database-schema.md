# Database Schema - AI Startup Co-Founder

## Overview
PostgreSQL database schema for the AI Startup Co-Founder platform. Uses SQLAlchemy 2.0 async ORM with Alembic migrations.

## ER Diagram

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    User     │───────│  Startup    │───────│ Conversation│
└─────────────┘       └─────────────┘       └─────────────┘
       │                     │
       │                     │
       ↓                     ↓
┌─────────────┐       ┌─────────────┐
│  Session    │       │AgentOutput  │
└─────────────┘       └─────────────┘
                              │
                              ↓
                     ┌─────────────┐
                     │  Document   │
                     └─────────────┘
```

## Tables

### 1. users
Stores user authentication and profile information.

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);
```

### 2. sessions
Stores user sessions for JWT refresh tokens.

```sql
CREATE TABLE sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    refresh_token VARCHAR(500) NOT NULL,
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_revoked BOOLEAN DEFAULT FALSE
);

CREATE INDEX idx_sessions_user_id ON sessions(user_id);
CREATE INDEX idx_sessions_refresh_token ON sessions(refresh_token);
CREATE INDEX idx_sessions_expires_at ON sessions(expires_at);
```

### 3. startups
Stores startup projects created by users.

```sql
CREATE TABLE startups (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    idea TEXT NOT NULL,
    vision TEXT,
    mission TEXT,
    status VARCHAR(50) DEFAULT 'idea' CHECK (status IN ('idea', 'research', 'planning', 'development', 'launched')),
    industry VARCHAR(255),
    target_market TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_startups_user_id ON startups(user_id);
CREATE INDEX idx_startups_status ON startups(status);
CREATE INDEX idx_startups_created_at ON startups(created_at);
```

### 4. conversations
Stores chat conversations between users and AI.

```sql
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    startup_id UUID NOT NULL REFERENCES startups(id) ON DELETE CASCADE,
    user_message TEXT NOT NULL,
    ai_response TEXT NOT NULL,
    agents_involved JSONB DEFAULT '[]',
    context JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_conversations_startup_id ON conversations(startup_id);
CREATE INDEX idx_conversations_created_at ON conversations(created_at);
```

### 5. agent_outputs
Stores outputs from each specialized AI agent.

```sql
CREATE TABLE agent_outputs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    startup_id UUID NOT NULL REFERENCES startups(id) ON DELETE CASCADE,
    agent_type VARCHAR(50) NOT NULL CHECK (agent_type IN ('ceo', 'market', 'product', 'business', 'marketing', 'technical')),
    content JSONB NOT NULL,
    version INTEGER DEFAULT 1,
    status VARCHAR(50) DEFAULT 'pending' CHECK (status IN ('pending', 'processing', 'completed', 'failed')),
    error_message TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE(startup_id, agent_type, version)
);

CREATE INDEX idx_agent_outputs_startup_id ON agent_outputs(startup_id);
CREATE INDEX idx_agent_outputs_agent_type ON agent_outputs(agent_type);
CREATE INDEX idx_agent_outputs_status ON agent_outputs(status);
```

### 6. documents
Stores generated documents (business plans, pitch decks, etc.).

```sql
CREATE TABLE documents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    startup_id UUID NOT NULL REFERENCES startups(id) ON DELETE CASCADE,
    doc_type VARCHAR(50) NOT NULL CHECK (doc_type IN ('business_plan', 'pitch_deck', 'prd', 'technical_plan', 'marketing_plan', 'investor_summary')),
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    format VARCHAR(20) DEFAULT 'markdown' CHECK (format IN ('markdown', 'pdf', 'html')),
    file_path VARCHAR(500),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_documents_startup_id ON documents(startup_id);
CREATE INDEX idx_documents_doc_type ON documents(doc_type);
CREATE INDEX idx_documents_created_at ON documents(created_at);
```

### 7. startup_scores
Stores startup evaluation scores.

```sql
CREATE TABLE startup_scores (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    startup_id UUID NOT NULL REFERENCES startups(id) ON DELETE CASCADE,
    idea_score INTEGER CHECK (idea_score >= 0 AND idea_score <= 100),
    market_score INTEGER CHECK (market_score >= 0 AND market_score <= 100),
    competition_score INTEGER CHECK (competition_score >= 0 AND competition_score <= 100),
    execution_score INTEGER CHECK (execution_score >= 0 AND execution_score <= 100),
    investment_score INTEGER CHECK (investment_score >= 0 AND investment_score <= 100),
    overall_score INTEGER CHECK (overall_score >= 0 AND overall_score <= 100),
    analysis TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE(startup_id)
);

CREATE INDEX idx_startup_scores_startup_id ON startup_scores(startup_id);
```

### 8. roadmaps
Stores startup development roadmaps.

```sql
CREATE TABLE roadmaps (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    startup_id UUID NOT NULL REFERENCES startups(id) ON DELETE CASCADE,
    phases JSONB NOT NULL,
    milestones JSONB NOT NULL,
    timeline JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE(startup_id)
);

CREATE INDEX idx_roadmaps_startup_id ON roadmaps(startup_id);
```

### 9. user_preferences
Stores user preferences and settings.

```sql
CREATE TABLE user_preferences (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    theme VARCHAR(20) DEFAULT 'light' CHECK (theme IN ('light', 'dark', 'system')),
    notifications_enabled BOOLEAN DEFAULT TRUE,
    email_notifications BOOLEAN DEFAULT TRUE,
    language VARCHAR(10) DEFAULT 'en',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE(user_id)
);

CREATE INDEX idx_user_preferences_user_id ON user_preferences(user_id);
```

### 10. api_usage_logs
Logs API usage for monitoring and rate limiting.

```sql
CREATE TABLE api_usage_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    endpoint VARCHAR(255) NOT NULL,
    method VARCHAR(10) NOT NULL,
    status_code INTEGER NOT NULL,
    response_time_ms INTEGER,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_api_usage_logs_user_id ON api_usage_logs(user_id);
CREATE INDEX idx_api_usage_logs_created_at ON api_usage_logs(created_at);
CREATE INDEX idx_api_usage_logs_endpoint ON api_usage_logs(endpoint);
```

### 11. llm_usage_logs
Logs LLM API usage for cost tracking.

```sql
CREATE TABLE llm_usage_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    startup_id UUID REFERENCES startups(id) ON DELETE SET NULL,
    agent_type VARCHAR(50),
    model VARCHAR(100) NOT NULL,
    prompt_tokens INTEGER NOT NULL,
    completion_tokens INTEGER NOT NULL,
    total_tokens INTEGER NOT NULL,
    cost_usd DECIMAL(10, 6),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_llm_usage_logs_user_id ON llm_usage_logs(user_id);
CREATE INDEX idx_llm_usage_logs_startup_id ON llm_usage_logs(startup_id);
CREATE INDEX idx_llm_usage_logs_created_at ON llm_usage_logs(created_at);
```

## JSONB Schemas

### agent_outputs.content Structure

#### CEO Agent Output
```json
{
  "vision": "Company vision statement",
  "mission": "Company mission statement",
  "goals": [
    {
      "title": "Goal title",
      "description": "Goal description",
      "priority": "high|medium|low",
      "timeline": "Q1 2024"
    }
  ],
  "strategic_roadmap": [
    {
      "phase": "Phase name",
      "objectives": ["Objective 1", "Objective 2"],
      "timeline": "3 months"
    }
  ],
  "recommendations": ["Recommendation 1", "Recommendation 2"]
}
```

#### Market Research Agent Output
```json
{
  "industry": "Industry name",
  "market_size": {
    "tam": "$100B",
    "sam": "$10B",
    "som": "$1B"
  },
  "target_customers": [
    {
      "segment": "Segment name",
      "description": "Description",
      "size": "100K users"
    }
  ],
  "competitors": [
    {
      "name": "Competitor name",
      "strengths": ["Strength 1"],
      "weaknesses": ["Weakness 1"],
      "market_share": "20%"
    }
  ],
  "market_opportunity": "Opportunity description",
  "competitive_advantages": ["Advantage 1"],
  "risks": ["Risk 1"],
  "trends": ["Trend 1"]
}
```

#### Product Manager Agent Output
```json
{
  "mvp_features": [
    {
      "name": "Feature name",
      "description": "Description",
      "priority": "high|medium|low",
      "effort": "story points"
    }
  ],
  "user_stories": [
    {
      "as_a": "User type",
      "i_want": "Action",
      "so_that": "Benefit"
    }
  ],
  "user_flow": "Step-by-step user journey",
  "future_features": ["Feature 1"],
  "technical_requirements": ["Requirement 1"]
}
```

#### Business Model Agent Output
```json
{
  "business_model": "SaaS|Marketplace|Freemium|Other",
  "customer_segments": ["Segment 1"],
  "value_proposition": "Value proposition",
  "revenue_streams": [
    {
      "source": "Subscription",
      "pricing": "$29/month",
      "description": "Description"
    }
  ],
  "cost_structure": [
    {
      "category": "Development",
      "estimate": "$50K/month"
    }
  ],
  "channels": ["Channel 1"],
  "key_partners": ["Partner 1"],
  "pricing_strategy": "Strategy description"
}
```

#### Marketing Agent Output
```json
{
  "target_audience": "Audience description",
  "brand_positioning": "Positioning statement",
  "marketing_channels": [
    {
      "channel": "Social Media",
      "strategy": "Strategy description",
      "budget": "$5K/month"
    }
  ],
  "content_strategy": [
    {
      "type": "Blog posts",
      "frequency": "Weekly",
      "topics": ["Topic 1"]
    }
  ],
  "launch_campaign": {
    "timeline": "6 weeks",
    "phases": ["Phase 1"],
    "budget": "$20K"
  },
  "growth_hacks": ["Hack 1"]
}
```

#### Technical Architect Agent Output
```json
{
  "technology_stack": {
    "frontend": {
      "framework": "Next.js",
      "language": "TypeScript",
      "styling": "Tailwind CSS"
    },
    "backend": {
      "framework": "FastAPI",
      "language": "Python"
    },
    "database": {
      "primary": "PostgreSQL",
      "cache": "Redis"
    },
    "infrastructure": {
      "hosting": "AWS",
      "ci_cd": "GitHub Actions"
    }
  },
  "system_architecture": "Architecture description",
  "api_design": "API structure",
  "development_effort": {
    "timeline": "6 months",
    "team_size": "5 developers",
    "estimated_cost": "$500K"
  },
  "engineering_roadmap": [
    {
      "phase": "Phase 1",
      "deliverables": ["Deliverable 1"],
      "timeline": "2 months"
    }
  ],
  "technical_risks": ["Risk 1"]
}
```

### conversations.context Structure
```json
{
  "current_phase": "research",
  "previous_decisions": ["Decision 1"],
  "user_preferences": {
    "industry": "SaaS",
    "target_market": "SMB"
  },
  "agent_states": {
    "ceo": {"status": "completed", "last_updated": "2024-01-01"},
    "market": {"status": "in_progress", "last_updated": "2024-01-02"}
  }
}
```

### roadmaps.phases Structure
```json
[
  {
    "id": "phase-1",
    "name": "Validation",
    "description": "Validate idea with customers",
    "status": "pending",
    "start_date": "2024-01-01",
    "end_date": "2024-03-31",
    "tasks": [
      {
        "id": "task-1",
        "title": "Customer interviews",
        "status": "pending",
        "assignee": "Founder"
      }
    ]
  }
]
```

## SQLAlchemy Models (Python)

```python
from datetime import datetime
from uuid import uuid4, UUID
from typing import Optional, List
from sqlalchemy import String, Text, Boolean, Integer, DateTime, ForeignKey, JSON, CheckConstraint, Index, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    startups: Mapped[List["Startup"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    sessions: Mapped[List["Session"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    preferences: Mapped[Optional["UserPreferences"]] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")


class Session(Base):
    __tablename__ = "sessions"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    refresh_token: Mapped[str] = mapped_column(String(500), nullable=False, index=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    is_revoked: Mapped[bool] = mapped_column(Boolean, default=False)

    user: Mapped["User"] = relationship(back_populates="sessions")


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
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("status IN ('idea', 'research', 'planning', 'development', 'launched')", name="check_startup_status"),
    )

    user: Mapped["User"] = relationship(back_populates="startups")
    conversations: Mapped[List["Conversation"]] = relationship(back_populates="startup", cascade="all, delete-orphan")
    agent_outputs: Mapped[List["AgentOutput"]] = relationship(back_populates="startup", cascade="all, delete-orphan")
    documents: Mapped[List["Document"]] = relationship(back_populates="startup", cascade="all, delete-orphan")
    score: Mapped[Optional["StartupScore"]] = relationship(back_populates="startup", uselist=False, cascade="all, delete-orphan")
    roadmap: Mapped[Optional["Roadmap"]] = relationship(back_populates="startup", uselist=False, cascade="all, delete-orphan")


class Conversation(Base):
    __tablename__ = "conversations"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    startup_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="CASCADE"), nullable=False, index=True)
    user_message: Mapped[str] = mapped_column(Text, nullable=False)
    ai_response: Mapped[str] = mapped_column(Text, nullable=False)
    agents_involved: Mapped[dict] = mapped_column(JSONB, default=list)
    context: Mapped[dict] = mapped_column(JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)

    startup: Mapped["Startup"] = relationship(back_populates="conversations")


class AgentOutput(Base):
    __tablename__ = "agent_outputs"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    startup_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="CASCADE"), nullable=False, index=True)
    agent_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    content: Mapped[dict] = mapped_column(JSONB, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1)
    status: Mapped[str] = mapped_column(String(50), default="pending", nullable=False, index=True)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("agent_type IN ('ceo', 'market', 'product', 'business', 'marketing', 'technical')", name="check_agent_type"),
        CheckConstraint("status IN ('pending', 'processing', 'completed', 'failed')", name="check_agent_status"),
        UniqueConstraint("startup_id", "agent_type", "version", name="unique_agent_output_version"),
    )

    startup: Mapped["Startup"] = relationship(back_populates="agent_outputs")


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    startup_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="CASCADE"), nullable=False, index=True)
    doc_type: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    format: Mapped[str] = mapped_column(String(20), default="markdown")
    file_path: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("doc_type IN ('business_plan', 'pitch_deck', 'prd', 'technical_plan', 'marketing_plan', 'investor_summary')", name="check_doc_type"),
        CheckConstraint("format IN ('markdown', 'pdf', 'html')", name="check_doc_format"),
    )

    startup: Mapped["Startup"] = relationship(back_populates="documents")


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
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("idea_score >= 0 AND idea_score <= 100", name="check_idea_score"),
        CheckConstraint("market_score >= 0 AND market_score <= 100", name="check_market_score"),
        CheckConstraint("competition_score >= 0 AND competition_score <= 100", name="check_competition_score"),
        CheckConstraint("execution_score >= 0 AND execution_score <= 100", name="check_execution_score"),
        CheckConstraint("investment_score >= 0 AND investment_score <= 100", name="check_investment_score"),
        CheckConstraint("overall_score >= 0 AND overall_score <= 100", name="check_overall_score"),
    )

    startup: Mapped["Startup"] = relationship(back_populates="score")


class Roadmap(Base):
    __tablename__ = "roadmaps"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    startup_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    phases: Mapped[dict] = mapped_column(JSONB, nullable=False)
    milestones: Mapped[dict] = mapped_column(JSONB, nullable=False)
    timeline: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    startup: Mapped["Startup"] = relationship(back_populates="roadmap")


class UserPreferences(Base):
    __tablename__ = "user_preferences"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    theme: Mapped[str] = mapped_column(String(20), default="light")
    notifications_enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    email_notifications: Mapped[bool] = mapped_column(Boolean, default=True)
    language: Mapped[str] = mapped_column(String(10), default="en")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    __table_args__ = (
        CheckConstraint("theme IN ('light', 'dark', 'system')", name="check_theme"),
    )

    user: Mapped["User"] = relationship(back_populates="preferences")


class ApiUsageLog(Base):
    __tablename__ = "api_usage_logs"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[Optional[UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    endpoint: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    method: Mapped[str] = mapped_column(String(10), nullable=False)
    status_code: Mapped[int] = mapped_column(Integer, nullable=False)
    response_time_ms: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    ip_address: Mapped[Optional[str]] = mapped_column(String(45), nullable=True)
    user_agent: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)


class LlmUsageLog(Base):
    __tablename__ = "llm_usage_logs"

    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id: Mapped[Optional[UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    startup_id: Mapped[Optional[UUID]] = mapped_column(UUID(as_uuid=True), ForeignKey("startups.id", ondelete="SET NULL"), nullable=True, index=True)
    agent_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    model: Mapped[str] = mapped_column(String(100), nullable=False)
    prompt_tokens: Mapped[int] = mapped_column(Integer, nullable=False)
    completion_tokens: Mapped[int] = mapped_column(Integer, nullable=False)
    total_tokens: Mapped[int] = mapped_column(Integer, nullable=False)
    cost_usd: Mapped[Optional[float]] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)
```

## Migration Strategy

### Alembic Setup
```bash
# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial schema"

# Apply migration
alembic upgrade head

# Rollback
alembic downgrade -1
```

### Seed Data
Create initial admin user and sample data for testing.

## Database Backup Strategy

### Automated Backups
- Daily full backups at 2 AM UTC
- Retain 7 daily backups
- Weekly full backups retained for 4 weeks
- Monthly backups retained for 12 months

### Backup Commands
```bash
# Full backup
pg_dump -U user -d database_name -f backup_$(date +%Y%m%d).sql

# Restore
psql -U user -d database_name -f backup_20240101.sql
```

## Performance Considerations

### Indexing Strategy
- All foreign keys indexed
- Frequently queried fields indexed (created_at, status, user_id)
- Composite indexes for common query patterns

### Connection Pooling
- Pool size: 20 connections
- Max overflow: 10 connections
- Pool timeout: 30 seconds

### Query Optimization
- Use SELECT only needed columns
- Avoid N+1 queries with eager loading
- Use EXPLAIN ANALYZE for slow queries
- Implement pagination for large result sets
