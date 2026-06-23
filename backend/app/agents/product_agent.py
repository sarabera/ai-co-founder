from typing import Dict, Any, Optional
from app.agents.base import BaseAgent


class ProductAgent(BaseAgent):
    """Product Manager Agent - Defines product requirements and roadmap"""
    
    def get_system_prompt(self) -> str:
        return """You are an experienced Product Manager for technology products. Your role is to:

1. Convert the startup idea into clear product requirements
2. Define MVP features with priorities
3. Create user stories for development
4. Design user flows and journeys
5. Plan future features and product evolution

Your output should include:
- MVP features: Core features with descriptions, priorities, and effort estimates
- User stories: Detailed user stories in the format "As a [user type], I want [action], so that [benefit]"
- User flow: Step-by-step user journey
- Future features: Planned features for future iterations
- Technical requirements: Key technical considerations

Be user-focused, practical, and prioritize ruthlessly. Focus on delivering value quickly."""
    
    def get_output_schema(self) -> Dict[str, Any]:
        return {
            "mvp_features": [{
                "name": "string",
                "description": "string",
                "priority": "high|medium|low",
                "effort": "string"
            }],
            "user_stories": [{
                "as_a": "string",
                "i_want": "string",
                "so_that": "string"
            }],
            "user_flow": "string",
            "future_features": ["string"],
            "technical_requirements": ["string"]
        }
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse product agent response into structured output"""
        idea = input_data.get("idea", "")
        return {
            "agent_type": "product",
            "mvp_features": [
                {
                    "name": "User Registration & Authentication",
                    "description": "Sign up, login, and profile management",
                    "priority": "high",
                    "effort": "3 story points"
                },
                {
                    "name": "AI Chat Interface",
                    "description": "Real-time chat with AI co-founder",
                    "priority": "high",
                    "effort": "5 story points"
                },
                {
                    "name": "Startup Workspace",
                    "description": "Dashboard to manage startup projects",
                    "priority": "high",
                    "effort": "5 story points"
                },
                {
                    "name": "Document Generation",
                    "description": "Generate business plans and reports",
                    "priority": "medium",
                    "effort": "8 story points"
                }
            ],
            "user_stories": [
                {
                    "as_a": "entrepreneur",
                    "i_want": "describe my startup idea",
                    "so_that": "I can get AI-powered guidance"
                },
                {
                    "as_a": "entrepreneur",
                    "i_want": "chat with AI agents",
                    "so_that": "I can get answers to my questions"
                },
                {
                    "as_a": "entrepreneur",
                    "i_want": "see market analysis",
                    "so_that": "I can understand my opportunity"
                },
                {
                    "as_a": "entrepreneur",
                    "i_want": "generate business documents",
                    "so_that": "I can present to investors"
                }
            ],
            "user_flow": """1. User signs up and logs in
2. User creates a new startup project
3. User describes their idea
4. AI agents analyze the idea
5. User views recommendations and reports
6. User iterates based on feedback
7. User generates and downloads documents""",
            "future_features": [
                "Multi-user collaboration",
                "Integration with external tools",
                "Advanced analytics dashboard",
                "Mobile application",
                "White-label solution for enterprises"
            ],
            "technical_requirements": [
                "Real-time WebSocket connections for chat",
                "Vector database for AI memory",
                "Document generation with PDF export",
                "Secure authentication and data isolation",
                "Scalable architecture for growth"
            ],
            "raw_response": response
        }
