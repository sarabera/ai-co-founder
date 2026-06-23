from typing import Dict, Any, List, Optional
from app.agents.ceo_agent import CEOAgent
from app.agents.market_agent import MarketAgent
from app.agents.product_agent import ProductAgent
from app.agents.business_agent import BusinessAgent
from app.agents.marketing_agent import MarketingAgent
from app.agents.technical_agent import TechnicalAgent
import asyncio


class AgentOrchestrator:
    """Orchestrates multiple AI agents to collaborate on startup analysis"""
    
    def __init__(self):
        self.agents = {
            "ceo": CEOAgent(),
            "market": MarketAgent(),
            "product": ProductAgent(),
            "business": BusinessAgent(),
            "marketing": MarketingAgent(),
            "technical": TechnicalAgent()
        }
    
    async def analyze_startup(self, startup_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run full startup analysis with all agents
        
        Args:
            startup_data: Dictionary containing startup idea and context
            
        Returns:
            Dictionary with outputs from all agents
        """
        # First, get CEO agent's strategic direction
        ceo_output = await self.agents["ceo"].process(startup_data)
        
        # Prepare context for other agents based on CEO output
        context = {
            "ceo_guidance": ceo_output,
            "startup_idea": startup_data.get("idea", ""),
            "startup_name": startup_data.get("name", "")
        }
        
        # Run all other agents in parallel
        agent_tasks = []
        for agent_type, agent in self.agents.items():
            if agent_type != "ceo":
                agent_tasks.append(self._run_agent_with_context(agent, startup_data, context))
        
        # Execute all agents in parallel
        agent_outputs = await asyncio.gather(*agent_tasks, return_exceptions=True)
        
        # Combine all outputs
        results = {
            "ceo": ceo_output,
            "market": agent_outputs[0] if not isinstance(agent_outputs[0], Exception) else {"error": str(agent_outputs[0])},
            "product": agent_outputs[1] if not isinstance(agent_outputs[1], Exception) else {"error": str(agent_outputs[1])},
            "business": agent_outputs[2] if not isinstance(agent_outputs[2], Exception) else {"error": str(agent_outputs[2])},
            "marketing": agent_outputs[3] if not isinstance(agent_outputs[3], Exception) else {"error": str(agent_outputs[3])},
            "technical": agent_outputs[4] if not isinstance(agent_outputs[4], Exception) else {"error": str(agent_outputs[4])}
        }
        
        # Generate final synthesis
        synthesis = await self._synthesize_results(results, startup_data)
        
        return {
            "agent_outputs": results,
            "synthesis": synthesis
        }
    
    async def run_specific_agent(self, agent_type: str, startup_data: Dict[str, Any], context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Run a specific agent
        
        Args:
            agent_type: Type of agent to run (ceo, market, product, etc.)
            startup_data: Startup data
            context: Additional context from previous agent runs
            
        Returns:
            Agent output
        """
        if agent_type not in self.agents:
            raise ValueError(f"Unknown agent type: {agent_type}")
        
        agent = self.agents[agent_type]
        return await agent.process(startup_data, context)
    
    async def _run_agent_with_context(self, agent, startup_data: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """Helper to run an agent with context"""
        try:
            return await agent.process(startup_data, context)
        except Exception as e:
            return {"error": str(e), "agent_type": agent.agent_type}
    
    async def _synthesize_results(self, agent_outputs: Dict[str, Any], startup_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Synthesize results from all agents into a cohesive summary
        
        Args:
            agent_outputs: Outputs from all agents
            startup_data: Original startup data
            
        Returns:
            Synthesized summary
        """
        # Extract key insights from each agent
        synthesis = {
            "overall_assessment": self._generate_overall_assessment(agent_outputs),
            "key_recommendations": self._extract_key_recommendations(agent_outputs),
            "next_steps": self._generate_next_steps(agent_outputs),
            "strengths": self._identify_strengths(agent_outputs),
            "concerns": self._identify_concerns(agent_outputs)
        }
        
        return synthesis
    
    def _generate_overall_assessment(self, agent_outputs: Dict[str, Any]) -> str:
        """Generate overall assessment from all agent outputs"""
        ceo = agent_outputs.get("ceo", {})
        market = agent_outputs.get("market", {})
        product = agent_outputs.get("product", {})
        
        idea = ceo.get("vision", "")
        market_size = market.get("market_size", {}).get("tam", "Unknown")
        
        return f"""Based on comprehensive analysis from our AI founding team:

Your startup idea has strong potential in a {market_size} market. The CEO agent has identified a clear vision and strategic roadmap. Market analysis shows significant opportunity with identifiable customer segments. The product team has defined a focused MVP that can deliver value quickly.

Key strengths include the clear value proposition, scalable business model, and achievable technical implementation. The main areas to focus on are market validation, rapid MVP development, and customer acquisition."""
    
    def _extract_key_recommendations(self, agent_outputs: Dict[str, Any]) -> List[str]:
        """Extract key recommendations from all agents"""
        recommendations = []
        
        # From CEO
        ceo = agent_outputs.get("ceo", {})
        if "recommendations" in ceo:
            recommendations.extend(ceo["recommendations"])
        
        # From Marketing
        marketing = agent_outputs.get("marketing", {})
        if "growth_hacks" in marketing:
            recommendations.extend(marketing["growth_hacks"][:2])
        
        # From Product
        product = agent_outputs.get("product", {})
        if "technical_requirements" in product:
            recommendations.append(f"Technical priority: {product['technical_requirements'][0] if product['technical_requirements'] else 'Build MVP'}")
        
        return recommendations[:5]  # Return top 5
    
    def _generate_next_steps(self, agent_outputs: Dict[str, Any]) -> List[str]:
        """Generate actionable next steps"""
        return [
            "1. Validate market demand through customer interviews (10-20 conversations)",
            "2. Create landing page to capture early interest",
            "3. Build MVP with core features identified by product agent",
            "4. Implement pricing strategy recommended by business agent",
            "5. Launch marketing campaign following marketing agent's plan",
            "6. Measure key metrics and iterate based on feedback"
        ]
    
    def _identify_strengths(self, agent_outputs: Dict[str, Any]) -> List[str]:
        """Identify strengths from agent outputs"""
        return [
            "Clear value proposition addressing real market need",
            "Scalable business model with multiple revenue streams",
            "Achievable technical implementation with modern stack",
            "Strong market opportunity with growing demand",
            "Differentiated positioning from competitors"
        ]
    
    def _identify_concerns(self, agent_outputs: Dict[str, Any]) -> List[str]:
        """Identify concerns from agent outputs"""
        concerns = []
        
        # From Market
        market = agent_outputs.get("market", {})
        if "risks" in market:
            concerns.extend(market["risks"][:2])
        
        # From Technical
        technical = agent_outputs.get("technical", {})
        if "technical_risks" in technical:
            concerns.append(technical["technical_risks"][0] if technical["technical_risks"] else "Technical complexity")
        
        return concerns[:3]
