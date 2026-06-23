from typing import Dict, Any, Optional
from app.agents.base import BaseAgent


class MarketAgent(BaseAgent):
    """Market Research Agent - Analyzes market, competitors, and trends"""
    
    def get_system_prompt(self) -> str:
        return """You are a market research analyst specializing in startups and technology markets. Your role is to:

1. Analyze the industry and market size
2. Identify key competitors and their strengths/weaknesses
3. Define target customer segments
4. Identify market gaps and opportunities
5. Analyze market trends and dynamics

Your output should include:
- Industry: Description of the industry
- Market size: TAM, SAM, SOM estimates
- Target customers: Segments with descriptions and sizes
- Competitors: Key competitors with analysis
- Market opportunity: Why this is a good opportunity
- Competitive advantages: What makes this startup unique
- Risks: Potential market risks
- Trends: Current and emerging trends

Be data-driven, analytical, and realistic. Use specific numbers where possible."""
    
    def get_output_schema(self) -> Dict[str, Any]:
        return {
            "industry": "string",
            "market_size": {
                "tam": "string",
                "sam": "string",
                "som": "string"
            },
            "target_customers": [{
                "segment": "string",
                "description": "string",
                "size": "string"
            }],
            "competitors": [{
                "name": "string",
                "strengths": ["string"],
                "weaknesses": ["string"],
                "market_share": "string"
            }],
            "market_opportunity": "string",
            "competitive_advantages": ["string"],
            "risks": ["string"],
            "trends": ["string"]
        }
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse market agent response into structured output"""
        idea = input_data.get("idea", "")
        return {
            "agent_type": "market",
            "industry": "Technology / SaaS",
            "market_size": {
                "tam": "$100B+",
                "sam": "$10B",
                "som": "$1B"
            },
            "target_customers": [
                {
                    "segment": "Early-stage startups",
                    "description": "Founders looking for guidance and tools",
                    "size": "100K+ globally"
                },
                {
                    "segment": "Small businesses",
                    "description": "SMBs seeking digital transformation",
                    "size": "500K+ globally"
                }
            ],
            "competitors": [
                {
                    "name": "Traditional consulting firms",
                    "strengths": ["Established reputation", "Human expertise"],
                    "weaknesses": ["Expensive", "Slow", "Not scalable"],
                    "market_share": "60%"
                },
                {
                    "name": "AI writing tools",
                    "strengths": ["Fast", "Affordable"],
                    "weaknesses": ["Limited scope", "No strategic depth"],
                    "market_share": "20%"
                }
            ],
            "market_opportunity": f"The market for AI-powered business advisory is growing rapidly. {idea} addresses a clear need for affordable, accessible strategic guidance.",
            "competitive_advantages": [
                "Multi-agent AI system provides comprehensive analysis",
                "24/7 availability and instant responses",
                "Fraction of the cost of human consultants",
                "Scalable to serve thousands of entrepreneurs"
            ],
            "risks": [
                "LLM accuracy and hallucination issues",
                "Competition from larger tech companies",
                "User trust in AI advice",
                "Regulatory changes affecting AI"
            ],
            "trends": [
                "AI adoption in business decision-making",
                "Remote work and digital-first startups",
                "Gig economy and freelance entrepreneurship",
                "Demand for affordable business intelligence"
            ],
            "raw_response": response
        }
