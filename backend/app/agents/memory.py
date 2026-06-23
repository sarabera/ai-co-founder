from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.conversation import Conversation as ConversationModel
from app.models.agent_output import AgentOutput as AgentOutputModel
import json


class ConversationMemory:
    """Manages conversation memory and context for AI agents"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_conversation_history(self, startup_id: str, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Get recent conversation history for a startup
        
        Args:
            startup_id: ID of the startup
            limit: Number of recent conversations to retrieve
            
        Returns:
            List of conversation dictionaries
        """
        result = await self.db.execute(
            select(ConversationModel)
            .where(ConversationModel.startup_id == startup_id)
            .order_by(ConversationModel.created_at.desc())
            .limit(limit)
        )
        conversations = result.scalars().all()
        
        return [
            {
                "user_message": conv.user_message,
                "ai_response": conv.ai_response,
                "agents_involved": conv.agents_involved,
                "context": conv.context,
                "created_at": conv.created_at.isoformat()
            }
            for conv in conversations
        ]
    
    async def get_agent_outputs(self, startup_id: str, agent_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Get agent outputs for a startup
        
        Args:
            startup_id: ID of the startup
            agent_type: Optional specific agent type to retrieve
            
        Returns:
            Dictionary of agent outputs
        """
        query = select(AgentOutputModel).where(AgentOutputModel.startup_id == startup_id)
        
        if agent_type:
            query = query.where(AgentOutputModel.agent_type == agent_type)
        
        result = await self.db.execute(query)
        outputs = result.scalars().all()
        
        if agent_type:
            # Return single output
            if outputs:
                latest = max(outputs, key=lambda x: x.version)
                return latest.content
            return {}
        else:
            # Return all outputs
            return {
                output.agent_type: output.content
                for output in outputs
            }
    
    async def save_conversation(
        self,
        startup_id: str,
        user_message: str,
        ai_response: str,
        agents_involved: List[str],
        context: Dict[str, Any]
    ) -> ConversationModel:
        """
        Save a conversation to the database
        
        Args:
            startup_id: ID of the startup
            user_message: User's message
            ai_response: AI's response
            agents_involved: List of agents involved in generating response
            context: Conversation context
            
        Returns:
            Saved conversation model
        """
        conversation = ConversationModel(
            startup_id=startup_id,
            user_message=user_message,
            ai_response=ai_response,
            agents_involved=agents_involved,
            context=context
        )
        
        self.db.add(conversation)
        await self.db.commit()
        await self.db.refresh(conversation)
        
        return conversation
    
    async def save_agent_output(
        self,
        startup_id: str,
        agent_type: str,
        content: Dict[str, Any]
    ) -> AgentOutputModel:
        """
        Save agent output to the database
        
        Args:
            startup_id: ID of the startup
            agent_type: Type of agent
            content: Agent output content
            
        Returns:
            Saved agent output model
        """
        # Get latest version for this agent
        result = await self.db.execute(
            select(AgentOutputModel)
            .where(
                AgentOutputModel.startup_id == startup_id,
                AgentOutputModel.agent_type == agent_type
            )
            .order_by(AgentOutputModel.version.desc())
        )
        latest = result.scalar_one_or_none()
        
        version = 1 if not latest else latest.version + 1
        
        agent_output = AgentOutputModel(
            startup_id=startup_id,
            agent_type=agent_type,
            content=content,
            version=version,
            status="completed"
        )
        
        self.db.add(agent_output)
        await self.db.commit()
        await self.db.refresh(agent_output)
        
        return agent_output
    
    async def build_context(self, startup_id: str) -> Dict[str, Any]:
        """
        Build comprehensive context for AI agents
        
        Args:
            startup_id: ID of the startup
            
        Returns:
            Context dictionary with conversation history and agent outputs
        """
        # Get recent conversations
        conversations = await self.get_conversation_history(startup_id, limit=10)
        
        # Get all agent outputs
        agent_outputs = await self.get_agent_outputs(startup_id)
        
        # Build context
        context = {
            "recent_conversations": conversations,
            "agent_outputs": agent_outputs,
            "conversation_count": len(conversations),
            "agents_run": list(agent_outputs.keys()),
            "last_updated": datetime.utcnow().isoformat()
        }
        
        return context
    
    async def get_summary(self, startup_id: str) -> str:
        """
        Generate a summary of the conversation history
        
        Args:
            startup_id: ID of the startup
            
        Returns:
            Summary string
        """
        conversations = await self.get_conversation_history(startup_id, limit=5)
        
        if not conversations:
            return "No conversation history yet."
        
        summary_parts = []
        for conv in conversations:
            summary_parts.append(f"User: {conv['user_message'][:100]}...")
            summary_parts.append(f"AI: {conv['ai_response'][:100]}...")
        
        return "\n".join(summary_parts)
