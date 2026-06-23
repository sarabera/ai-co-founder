from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.db.session import get_db
from app.schemas.startup import StartupCreate, StartupUpdate, Startup
from app.models.startup import Startup as StartupModel
from app.models.user import User as UserModel
from app.api.deps import get_current_user

router = APIRouter()


@router.get("", response_model=List[Startup])
async def list_startups(
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(StartupModel)
        .where(StartupModel.user_id == current_user.id)
        .offset(skip)
        .limit(limit)
    )
    startups = result.scalars().all()
    return startups


@router.post("", response_model=Startup, status_code=status.HTTP_201_CREATED)
async def create_startup(
    startup_in: StartupCreate,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    startup = StartupModel(
        **startup_in.model_dump(),
        user_id=current_user.id,
        status="idea"
    )
    db.add(startup)
    await db.commit()
    await db.refresh(startup)
    return startup


@router.get("/{startup_id}", response_model=Startup)
async def get_startup(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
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
    
    return startup


@router.put("/{startup_id}", response_model=Startup)
async def update_startup(
    startup_id: str,
    startup_in: StartupUpdate,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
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
    
    update_data = startup_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(startup, field, value)
    
    await db.commit()
    await db.refresh(startup)
    return startup


@router.delete("/{startup_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_startup(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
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
    
    await db.delete(startup)
    await db.commit()
    return None
