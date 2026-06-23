from typing import Dict, Any, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime, timedelta
from app.models.user import User as UserModel
from app.models.startup import Startup as StartupModel
from app.models.conversation import Conversation as ConversationModel
from app.models.agent_output import AgentOutput as AgentOutputModel
from app.models.llm_usage_log import LlmUsageLog as LlmUsageLogModel


class AnalyticsService:
    """Service for analytics and monitoring"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_user_analytics(self, user_id: str) -> Dict[str, Any]:
        """Get analytics for a specific user"""
        # Get user's startups count
        startups_result = await self.db.execute(
            select(func.count(StartupModel.id))
            .where(StartupModel.user_id == user_id)
        )
        startups_count = startups_result.scalar() or 0
        
        # Get total conversations
        conversations_result = await self.db.execute(
            select(func.count(ConversationModel.id))
            .join(StartupModel, ConversationModel.startup_id == StartupModel.id)
            .where(StartupModel.user_id == user_id)
        )
        conversations_count = conversations_result.scalar() or 0
        
        # Get documents generated
        from app.models.document import Document as DocumentModel
        documents_result = await self.db.execute(
            select(func.count(DocumentModel.id))
            .join(StartupModel, DocumentModel.startup_id == StartupModel.id)
            .where(StartupModel.user_id == user_id)
        )
        documents_count = documents_result.scalar() or 0
        
        # Get LLM usage
        llm_result = await self.db.execute(
            select(func.sum(LlmUsageLogModel.total_tokens))
            .where(LlmUsageLogModel.user_id == user_id)
        )
        total_tokens = llm_result.scalar() or 0
        
        # Calculate estimated cost (assuming $0.01 per 1K tokens)
        estimated_cost = (total_tokens / 1000) * 0.01
        
        return {
            "startups_count": startups_count,
            "conversations_count": conversations_count,
            "documents_count": documents_count,
            "total_tokens_used": total_tokens,
            "estimated_cost_usd": round(estimated_cost, 2),
            "analytics_date": datetime.utcnow().isoformat()
        }
    
    async def get_platform_analytics(self, days: int = 30) -> Dict[str, Any]:
        """Get platform-wide analytics for the last N days"""
        date_threshold = datetime.utcnow() - timedelta(days=days)
        
        # Total users
        users_result = await self.db.execute(
            select(func.count(UserModel.id))
            .where(UserModel.created_at >= date_threshold)
        )
        new_users = users_result.scalar() or 0
        
        # Total users all time
        total_users_result = await self.db.execute(
            select(func.count(UserModel.id))
        )
        total_users = total_users_result.scalar() or 0
        
        # Total startups
        startups_result = await self.db.execute(
            select(func.count(StartupModel.id))
            .where(StartupModel.created_at >= date_threshold)
        )
        new_startups = startups_result.scalar() or 0
        
        # Total startups all time
        total_startups_result = await self.db.execute(
            select(func.count(StartupModel.id))
        )
        total_startups = total_startups_result.scalar() or 0
        
        # Total conversations
        conversations_result = await self.db.execute(
            select(func.count(ConversationModel.id))
            .where(ConversationModel.created_at >= date_threshold)
        )
        conversations_count = conversations_result.scalar() or 0
        
        # Agent usage
        agent_usage_result = await self.db.execute(
            select(AgentOutputModel.agent_type, func.count(AgentOutputModel.id))
            .where(AgentOutputModel.created_at >= date_threshold)
            .group_by(AgentOutputModel.agent_type)
        )
        agent_usage = {row[0]: row[1] for row in agent_usage_result.all()}
        
        # LLM usage
        llm_tokens_result = await self.db.execute(
            select(func.sum(LlmUsageLogModel.total_tokens))
            .where(LlmUsageLogModel.created_at >= date_threshold)
        )
        total_tokens = llm_tokens_result.scalar() or 0
        
        llm_cost_result = await self.db.execute(
            select(func.sum(LlmUsageLogModel.cost_usd))
            .where(LlmUsageLogModel.created_at >= date_threshold)
        )
        total_cost = llm_cost_result.scalar() or 0
        
        return {
            "period_days": days,
            "new_users": new_users,
            "total_users": total_users,
            "new_startups": new_startups,
            "total_startups": total_startups,
            "conversations_count": conversations_count,
            "agent_usage": agent_usage,
            "total_tokens_used": total_tokens,
            "total_cost_usd": round(total_cost, 2) if total_cost else 0,
            "analytics_date": datetime.utcnow().isoformat()
        }
    
    async def get_llm_usage_analytics(self, user_id: str, days: int = 30) -> Dict[str, Any]:
        """Get LLM usage analytics for a user"""
        date_threshold = datetime.utcnow() - timedelta(days=days)
        
        # Get usage logs
        result = await self.db.execute(
            select(LlmUsageLogModel)
            .where(
                LlmUsageLogModel.user_id == user_id,
                LlmUsageLogModel.created_at >= date_threshold
            )
            .order_by(LlmUsageLogModel.created_at.desc())
        )
        logs = result.scalars().all()
        
        # Calculate statistics
        total_tokens = sum(log.total_tokens for log in logs)
        total_cost = sum(log.cost_usd or 0 for log in logs)
        
        # Usage by agent type
        agent_usage = {}
        for log in logs:
            agent_type = log.agent_type or "unknown"
            if agent_type not in agent_usage:
                agent_usage[agent_type] = {"tokens": 0, "calls": 0, "cost": 0}
            agent_usage[agent_type]["tokens"] += log.total_tokens
            agent_usage[agent_type]["calls"] += 1
            agent_usage[agent_type]["cost"] += log.cost_usd or 0
        
        # Usage by model
        model_usage = {}
        for log in logs:
            model = log.model
            if model not in model_usage:
                model_usage[model] = {"tokens": 0, "calls": 0, "cost": 0}
            model_usage[model]["tokens"] += log.total_tokens
            model_usage[model]["calls"] += 1
            model_usage[model]["cost"] += log.cost_usd or 0
        
        return {
            "period_days": days,
            "total_tokens": total_tokens,
            "total_cost_usd": round(total_cost, 2),
            "total_calls": len(logs),
            "usage_by_agent": agent_usage,
            "usage_by_model": model_usage,
            "recent_logs": [
                {
                    "agent_type": log.agent_type,
                    "model": log.model,
                    "tokens": log.total_tokens,
                    "cost": log.cost_usd,
                    "created_at": log.created_at.isoformat()
                }
                for log in logs[:10]
            ]
        }
    
    async def get_startup_analytics(self, startup_id: str) -> Dict[str, Any]:
        """Get analytics for a specific startup"""
        # Get conversation count
        conv_result = await self.db.execute(
            select(func.count(ConversationModel.id))
            .where(ConversationModel.startup_id == startup_id)
        )
        conversations_count = conv_result.scalar() or 0
        
        # Get agent outputs
        agent_result = await self.db.execute(
            select(AgentOutputModel.agent_type, func.count(AgentOutputModel.id))
            .where(AgentOutputModel.startup_id == startup_id)
            .group_by(AgentOutputModel.agent_type)
        )
        agent_outputs = {row[0]: row[1] for row in agent_result.all()}
        
        # Get documents count
        from app.models.document import Document as DocumentModel
        doc_result = await self.db.execute(
            select(func.count(DocumentModel.id))
            .where(DocumentModel.startup_id == startup_id)
        )
        documents_count = doc_result.scalar() or 0
        
        # Get LLM usage for this startup
        llm_result = await self.db.execute(
            select(func.sum(LlmUsageLogModel.total_tokens))
            .where(LlmUsageLogModel.startup_id == startup_id)
        )
        total_tokens = llm_result.scalar() or 0
        
        return {
            "conversations_count": conversations_count,
            "agent_outputs": agent_outputs,
            "documents_count": documents_count,
            "total_tokens_used": total_tokens,
            "analytics_date": datetime.utcnow().isoformat()
        }
