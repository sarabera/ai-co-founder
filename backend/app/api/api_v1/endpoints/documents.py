from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.db.session import get_db
from app.models.document import Document as DocumentModel
from app.models.startup import Startup as StartupModel
from app.models.user import User as UserModel
from app.services.document_service import DocumentService
from app.api.deps import get_current_user

router = APIRouter()


@router.get("/{startup_id}")
async def list_documents(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List all documents for a startup"""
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
    
    document_service = DocumentService(db)
    documents = await document_service.get_documents(startup_id)
    
    return documents


@router.post("/{startup_id}/business-plan")
async def generate_business_plan(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate business plan document"""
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
    
    document_service = DocumentService(db)
    document = await document_service.generate_business_plan(startup_id)
    
    return document


@router.post("/{startup_id}/pitch-deck")
async def generate_pitch_deck(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate pitch deck document"""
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
    
    document_service = DocumentService(db)
    document = await document_service.generate_pitch_deck(startup_id)
    
    return document


@router.post("/{startup_id}/prd")
async def generate_prd(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate Product Requirements Document"""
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
    
    document_service = DocumentService(db)
    document = await document_service.generate_prd(startup_id)
    
    return document


@router.post("/{startup_id}/technical-plan")
async def generate_technical_plan(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate technical architecture document"""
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
    
    document_service = DocumentService(db)
    document = await document_service.generate_technical_plan(startup_id)
    
    return document


@router.post("/{startup_id}/marketing-plan")
async def generate_marketing_plan(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate marketing strategy document"""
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
    
    document_service = DocumentService(db)
    document = await document_service.generate_marketing_plan(startup_id)
    
    return document


@router.post("/{startup_id}/investor-summary")
async def generate_investor_summary(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate investor summary document"""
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
    
    document_service = DocumentService(db)
    document = await document_service.generate_investor_summary(startup_id)
    
    return document


@router.get("/doc/{document_id}")
async def get_document(
    document_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get a specific document"""
    document_service = DocumentService(db)
    document = await document_service.get_document(document_id)
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )
    
    # Verify user owns the startup
    result = await db.execute(
        select(StartupModel)
        .where(
            StartupModel.id == document["startup_id"],
            StartupModel.user_id == current_user.id
        )
    )
    startup = result.scalar_one_or_none()
    
    if not startup:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied",
        )
    
    return document
