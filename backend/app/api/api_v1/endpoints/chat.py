from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.db.session import get_db
from app.schemas.chat import ChatMessage, ChatResponse, Conversation
from app.models.conversation import Conversation as ConversationModel
from app.models.startup import Startup as StartupModel
from app.models.user import User as UserModel
from app.api.deps import get_current_user
from app.services.agent_service import AgentService

router = APIRouter()


@router.post("/{startup_id}", response_model=ChatResponse)
async def send_message(
    startup_id: str,
    message: ChatMessage,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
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
    
    # Use AgentService to process message with AI agents
    agent_service = AgentService(db)
    try:
        result = await agent_service.process_user_message(
            startup_id=startup_id,
            user_message=message.message
        )
        
        return ChatResponse(
            response=result["response"],
            agents_involved=result["agents_involved"],
            context=result["context"]
        )
    except Exception as e:
        # Fallback to error message if agent service fails
        ai_response = f"I encountered an error processing your request: {str(e)}. Please try again or contact support."
        
        conversation = ConversationModel(
            startup_id=startup_id,
            user_message=message.message,
            ai_response=ai_response,
            agents_involved=[],
            context={}
        )
        db.add(conversation)
        await db.commit()
        await db.refresh(conversation)
        
        return ChatResponse(
            response=ai_response,
            agents_involved=[],
            context={}
        )


@router.get("/{startup_id}/history", response_model=List[Conversation])
async def get_conversation_history(
    startup_id: str,
    skip: int = 0,
    limit: int = 100,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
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
    
    result = await db.execute(
        select(ConversationModel)
        .where(ConversationModel.startup_id == startup_id)
        .order_by(ConversationModel.created_at.desc())
        .offset(skip)
        .limit(limit)
    )
    conversations = result.scalars().all()
    return conversations


@router.post("/{startup_id}/analyze")
async def run_full_analysis(
    startup_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Run full startup analysis with all agents"""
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
    
    # Run full analysis
    agent_service = AgentService(db)
    analysis_result = await agent_service.run_full_analysis(startup_id)
    
    return analysis_result


@router.post("/{startup_id}/agent/{agent_type}")
async def run_specific_agent(
    startup_id: str,
    agent_type: str,
    current_user: UserModel = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Run a specific agent for the startup"""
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
    
    # Validate agent type
    valid_agents = ["ceo", "market", "product", "business", "marketing", "technical"]
    if agent_type not in valid_agents:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid agent type. Must be one of: {', '.join(valid_agents)}"
        )
    
    # Run specific agent
    agent_service = AgentService(db)
    agent_output = await agent_service.run_specific_agent(startup_id, agent_type)
    
    return agent_output
