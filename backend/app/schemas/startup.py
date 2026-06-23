from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID
from typing import Optional


class StartupBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    idea: str = Field(..., min_length=10)
    vision: Optional[str] = None
    mission: Optional[str] = None
    industry: Optional[str] = None
    target_market: Optional[str] = None


class StartupCreate(StartupBase):
    pass


class StartupUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    idea: Optional[str] = Field(None, min_length=10)
    vision: Optional[str] = None
    mission: Optional[str] = None
    status: Optional[str] = None
    industry: Optional[str] = None
    target_market: Optional[str] = None


class StartupInDB(StartupBase):
    id: UUID
    user_id: UUID
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class Startup(StartupInDB):
    pass
