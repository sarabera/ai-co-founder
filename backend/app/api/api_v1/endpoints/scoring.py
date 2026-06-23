from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.startup import Startup as StartupModel
from app.models.user import User as UserModel
from app.services.scoring_service import ScoringService
from app.api.deps import get_current_user

router = APIRouter()


@router.post("/{startup_id}/calculate")
async def calculate_score(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Calculate startup score"""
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
    
    scoring_service = ScoringService(db)
    score = await scoring_service.calculate_startup_score(startup_id)
    
    return score


@router.get("/{startup_id}")
async def get_score(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get existing startup score"""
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
    
    scoring_service = ScoringService(db)
    score = await scoring_service.get_score(startup_id)
    
    if not score:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Score not found. Calculate score first.",
        )
    
    return score
