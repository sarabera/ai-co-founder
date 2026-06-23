from typing import Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from app.agents.orchestrator import AgentOrchestrator
from app.agents.memory import ConversationMemory
from app.models.startup import Startup as StartupModel


class AgentService:
    """Service for managing AI agent operations"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
        self.orchestrator = AgentOrchestrator()
        self.memory = ConversationMemory(db)
    
    async def process_user_message(
        self,
        startup_id: str,
        user_message: str,
        startup_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Process a user message with AI agents
        
        Args:
            startup_id: ID of the startup
            user_message: User's message
            startup_data: Optional startup data for context
            
        Returns:
            Response with AI message and metadata
        """
        # Get startup data if not provided
        if not startup_data:
            startup_data = await self._get_startup_data(startup_id)
        
        # Build context from memory
        context = await self.memory.build_context(startup_id)
        
        # Determine which agents to invoke based on message
        agents_to_invoke = self._determine_agents(user_message, context)
        
        # Run agents
        if "all" in agents_to_invoke:
            # Full analysis with all agents
            result = await self.orchestrator.analyze_startup(startup_data)
            
            # Save agent outputs
            for agent_type, output in result["agent_outputs"].items():
                if "error" not in output:
                    await self.memory.save_agent_output(startup_id, agent_type, output)
            
            # Generate response from synthesis
            ai_response = self._format_synthesis_response(result["synthesis"])
            agents_involved = list(result["agent_outputs"].keys())
            
        else:
            # Run specific agents
            agent_outputs = {}
            for agent_type in agents_to_invoke:
                try:
                    output = await self.orchestrator.run_specific_agent(
                        agent_type,
                        startup_data,
                        context
                    )
                    agent_outputs[agent_type] = output
                    await self.memory.save_agent_output(startup_id, agent_type, output)
                except Exception as e:
                    agent_outputs[agent_type] = {"error": str(e)}
            
            # Generate response from specific agent outputs
            ai_response = self._format_agent_response(agent_outputs)
            agents_involved = list(agent_outputs.keys())
        
        # Save conversation
        await self.memory.save_conversation(
            startup_id,
            user_message,
            ai_response,
            agents_involved,
            context
        )
        
        return {
            "response": ai_response,
            "agents_involved": agents_involved,
            "context": context
        }
    
    async def run_full_analysis(self, startup_id: str) -> Dict[str, Any]:
        """
        Run full startup analysis with all agents
        
        Args:
            startup_id: ID of the startup
            
        Returns:
            Complete analysis results
        """
        # Get startup data
        startup_data = await self._get_startup_data(startup_id)
        
        # Run full analysis
        result = await self.orchestrator.analyze_startup(startup_data)
        
        # Save agent outputs
        for agent_type, output in result["agent_outputs"].items():
            if "error" not in output:
                await self.memory.save_agent_output(startup_id, agent_type, output)
        
        return result
    
    async def run_specific_agent(
        self,
        startup_id: str,
        agent_type: str
    ) -> Dict[str, Any]:
        """
        Run a specific agent for a startup
        
        Args:
            startup_id: ID of the startup
            agent_type: Type of agent to run
            
        Returns:
            Agent output
        """
        # Get startup data
        startup_data = await self._get_startup_data(startup_id)
        
        # Build context
        context = await self.memory.build_context(startup_id)
        
        # Run agent
        output = await self.orchestrator.run_specific_agent(
            agent_type,
            startup_data,
            context
        )
        
        # Save output
        await self.memory.save_agent_output(startup_id, agent_type, output)
        
        return output
    
    async def _get_startup_data(self, startup_id: str) -> Dict[str, Any]:
        """Get startup data from database"""
        result = await self.db.execute(
            select(StartupModel).where(StartupModel.id == startup_id)
        )
        startup = result.scalar_one_or_none()
        
        if not startup:
            raise ValueError(f"Startup not found: {startup_id}")
        
        return {
            "id": str(startup.id),
            "name": startup.name,
            "idea": startup.idea,
            "vision": startup.vision,
            "mission": startup.mission,
            "industry": startup.industry,
            "target_market": startup.target_market
        }
    
    def _determine_agents(self, user_message: str, context: Dict[str, Any]) -> list:
        """
        Determine which agents to invoke based on user message
        
        Args:
            user_message: User's message
            context: Conversation context
            
        Returns:
            List of agent types to invoke
        """
        message_lower = user_message.lower()
        
        # Keywords for different agents
        agent_keywords = {
            "market": ["market", "competitor", "industry", "trend", "customer"],
            "product": ["product", "feature", "mvp", "user story", "roadmap"],
            "business": ["business model", "pricing", "revenue", "cost", "monetization"],
            "marketing": ["marketing", "growth", "campaign", "launch", "brand"],
            "technical": ["technical", "architecture", "stack", "technology", "infrastructure"],
            "ceo": ["strategy", "vision", "mission", "goal", "roadmap"]
        }
        
        # Check for specific agent requests
        for agent_type, keywords in agent_keywords.items():
            if any(keyword in message_lower for keyword in keywords):
                return [agent_type]
        
        # Check for full analysis request
        full_analysis_keywords = ["analyze", "analysis", "full", "complete", "all agents"]
        if any(keyword in message_lower for keyword in full_analysis_keywords):
            return ["all"]
        
        # Default: CEO agent for general questions
        return ["ceo"]
    
    def _format_synthesis_response(self, synthesis: Dict[str, Any]) -> str:
        """Format synthesis into a readable response"""
        response_parts = []
        
        if "overall_assessment" in synthesis:
            response_parts.append(synthesis["overall_assessment"])
        
        if "key_recommendations" in synthesis:
            response_parts.append("\n\nKey Recommendations:")
            for rec in synthesis["key_recommendations"]:
                response_parts.append(f"- {rec}")
        
        if "next_steps" in synthesis:
            response_parts.append("\n\nNext Steps:")
            for step in synthesis["next_steps"]:
                response_parts.append(step)
        
        if "strengths" in synthesis:
            response_parts.append("\n\nStrengths:")
            for strength in synthesis["strengths"]:
                response_parts.append(f"- {strength}")
        
        if "concerns" in synthesis:
            response_parts.append("\n\nAreas to Watch:")
            for concern in synthesis["concerns"]:
                response_parts.append(f"- {concern}")
        
        return "\n".join(response_parts)
    
    def _format_agent_response(self, agent_outputs: Dict[str, Any]) -> str:
        """Format specific agent output into a readable response"""
        response_parts = []
        
        for agent_type, output in agent_outputs.items():
            if "error" in output:
                response_parts.append(f"Error in {agent_type} agent: {output['error']}")
            else:
                response_parts.append(f"Analysis from {agent_type.upper()} agent:")
                
                # Format based on agent type
                if agent_type == "ceo":
                    if "vision" in output:
                        response_parts.append(f"Vision: {output['vision']}")
                    if "recommendations" in output:
                        response_parts.append("\nRecommendations:")
                        for rec in output["recommendations"][:3]:
                            response_parts.append(f"- {rec}")
                
                elif agent_type == "market":
                    if "market_opportunity" in output:
                        response_parts.append(f"Market Opportunity: {output['market_opportunity']}")
                    if "competitive_advantages" in output:
                        response_parts.append("\nCompetitive Advantages:")
                        for adv in output["competitive_advantages"][:3]:
                            response_parts.append(f"- {adv}")
                
                elif agent_type == "product":
                    if "mvp_features" in output:
                        response_parts.append("\nMVP Features:")
                        for feature in output["mvp_features"][:3]:
                            response_parts.append(f"- {feature['name']}: {feature['description']}")
                
                elif agent_type == "business":
                    if "business_model" in output:
                        response_parts.append(f"Business Model: {output['business_model']}")
                    if "revenue_streams" in output:
                        response_parts.append("\nRevenue Streams:")
                        for stream in output["revenue_streams"][:2]:
                            response_parts.append(f"- {stream['source']}: {stream['pricing']}")
                
                elif agent_type == "marketing":
                    if "target_audience" in output:
                        response_parts.append(f"Target Audience: {output['target_audience']}")
                    if "growth_hacks" in output:
                        response_parts.append("\nGrowth Tactics:")
                        for hack in output["growth_hacks"][:3]:
                            response_parts.append(f"- {hack}")
                
                elif agent_type == "technical":
                    if "development_effort" in output:
                        effort = output["development_effort"]
                        response_parts.append(f"Timeline: {effort.get('timeline', 'TBD')}")
                        response_parts.append(f"Team Size: {effort.get('team_size', 'TBD')}")
                
                response_parts.append("\n")
        
        return "\n".join(response_parts)
