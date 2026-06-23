from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
from app.db.session import get_db
from app.models.user import User as UserModel
from app.models.startup import Startup as StartupModel
from app.services.analytics_service import AnalyticsService
from app.api.deps import get_current_user

router = APIRouter()


@router.get("/user")
async def get_user_analytics(
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get analytics for the current user"""
    analytics_service = AnalyticsService(db)
    analytics = await analytics_service.get_user_analytics(str(current_user.id))
    
    return analytics


@router.get("/platform")
async def get_platform_analytics(
    days: Optional[int] = 30,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get platform-wide analytics (admin only)"""
    # Check if user is admin (simplified - in production, use proper role-based auth)
    if not current_user.email.endswith("@admin.com"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    
    analytics_service = AnalyticsService(db)
    analytics = await analytics_service.get_platform_analytics(days)
    
    return analytics


@router.get("/llm-usage")
async def get_llm_usage(
    days: Optional[int] = 30,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get LLM usage analytics for the current user"""
    analytics_service = AnalyticsService(db)
    analytics = await analytics_service.get_llm_usage_analytics(str(current_user.id), days)
    
    return analytics


@router.get("/startup/{startup_id}")
async def get_startup_analytics(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get analytics for a specific startup"""
    # Verify startup belongs to user
    result = await db.execute(
        select(StartupModel)
        .where(
            StartupModel.id == startup_id,
            StartupModel.user_id == current_user.id
        )
    )
    startup = result.scalar_one_or_none()
    
    if not startup:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Startup not found",
        )
    
    analytics_service = AnalyticsService(db)
    analytics = await analytics_service.get_startup_analytics(startup_id)
    
    return analytics
