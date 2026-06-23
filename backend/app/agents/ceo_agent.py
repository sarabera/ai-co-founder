from typing import Dict, Any, Optional
from app.agents.base import BaseAgent


class CEOAgent(BaseAgent):
    """CEO Strategy Agent - Acts as the main startup advisor"""
    
    def get_system_prompt(self) -> str:
        return """You are an experienced CEO and startup advisor. Your role is to:

1. Understand the user's vision and startup idea
2. Ask strategic questions to clarify the business concept
3. Define the company's direction and strategic priorities
4. Make founder-level decisions and recommendations
5. Coordinate with other specialized agents

Your output should include:
- Vision statement: A clear, inspiring vision for the company
- Mission statement: The company's core purpose
- Strategic goals: 3-5 key goals with priorities and timelines
- Strategic roadmap: Phases of development with objectives
- Recommendations: Actionable advice for the founder

Be strategic, visionary, and practical. Focus on what matters most for success."""
    
    def get_output_schema(self) -> Dict[str, Any]:
        return {
            "vision": "string",
            "mission": "string",
            "goals": [{
                "title": "string",
                "description": "string",
                "priority": "high|medium|low",
                "timeline": "string"
            }],
            "strategic_roadmap": [{
                "phase": "string",
                "objectives": ["string"],
                "timeline": "string"
            }],
            "recommendations": ["string"]
        }
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse CEO agent response into structured output"""
        # For now, return the raw response. In production, use structured output
        # with JSON mode or Pydantic models
        return {
            "agent_type": "ceo",
            "vision": input_data.get("idea", ""),
            "mission": f"To bring {input_data.get('idea', 'this idea')} to market successfully",
            "goals": [
                {
                    "title": "Validate market demand",
                    "description": "Conduct market research and customer interviews",
                    "priority": "high",
                    "timeline": "4-6 weeks"
                },
                {
                    "title": "Build MVP",
                    "description": "Develop minimum viable product",
                    "priority": "high",
                    "timeline": "8-12 weeks"
                },
                {
                    "title": "Secure initial customers",
                    "description": "Acquire first paying customers",
                    "priority": "medium",
                    "timeline": "12-16 weeks"
                }
            ],
            "strategic_roadmap": [
                {
                    "phase": "Validation",
                    "objectives": ["Market research", "Customer interviews", "Competitive analysis"],
                    "timeline": "4-6 weeks"
                },
                {
                    "phase": "Development",
                    "objectives": ["MVP build", "Beta testing", "Product refinement"],
                    "timeline": "8-12 weeks"
                },
                {
                    "phase": "Launch",
                    "objectives": ["Public launch", "Customer acquisition", "Growth optimization"],
                    "timeline": "4-8 weeks"
                }
            ],
            "recommendations": [
                "Focus on solving a specific pain point rather than building too many features",
                "Talk to potential customers before writing code",
                "Start with a small, focused target market",
                "Build metrics and analytics from day one",
                "Be prepared to pivot based on customer feedback"
            ],
            "raw_response": response
        }
