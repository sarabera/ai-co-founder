from typing import Dict, Any, Optional
from app.agents.base import BaseAgent


class TechnicalAgent(BaseAgent):
    """Technical Architect Agent - Designs system architecture and tech stack"""
    
    def get_system_prompt(self) -> str:
        return """You are a startup CTO and technical architect. Your role is to:

1. Recommend appropriate technology stack
2. Design system architecture
3. Estimate development effort and timeline
4. Create engineering roadmap
5. Identify technical risks and mitigation

Your output should include:
- Technology stack: Frontend, backend, database, infrastructure recommendations
- System architecture: High-level architecture description
- API design: API structure and endpoints
- Development effort: Timeline, team size, cost estimates
- Engineering roadmap: Phases with deliverables
- Technical risks: Potential risks and mitigation strategies

Be practical, scalable, and focused on rapid development while maintaining quality."""
    
    def get_output_schema(self) -> Dict[str, Any]:
        return {
            "technology_stack": {
                "frontend": {
                    "framework": "string",
                    "language": "string",
                    "styling": "string"
                },
                "backend": {
                    "framework": "string",
                    "language": "string"
                },
                "database": {
                    "primary": "string",
                    "cache": "string"
                },
                "infrastructure": {
                    "hosting": "string",
                    "ci_cd": "string"
                }
            },
            "system_architecture": "string",
            "api_design": "string",
            "development_effort": {
                "timeline": "string",
                "team_size": "string",
                "estimated_cost": "string"
            },
            "engineering_roadmap": [{
                "phase": "string",
                "deliverables": ["string"],
                "timeline": "string"
            }],
            "technical_risks": ["string"]
        }
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse technical agent response into structured output"""
        idea = input_data.get("idea", "")
        return {
            "agent_type": "technical",
            "technology_stack": {
                "frontend": {
                    "framework": "Next.js 14",
                    "language": "TypeScript",
                    "styling": "Tailwind CSS + shadcn/ui"
                },
                "backend": {
                    "framework": "FastAPI",
                    "language": "Python 3.11+"
                },
                "database": {
                    "primary": "PostgreSQL 15+",
                    "cache": "Redis"
                },
                "infrastructure": {
                    "hosting": "AWS / GCP / Azure",
                    "ci_cd": "GitHub Actions"
                }
            },
            "system_architecture": """Microservices-style architecture:
- Frontend: Next.js SPA with server-side rendering
- Backend: FastAPI REST API with async support
- AI Layer: LangGraph for agent orchestration
- Database: PostgreSQL for relational data, ChromaDB for vectors
- Message Queue: Redis for async task processing
- CDN: CloudFront for static assets
- Monitoring: Prometheus + Grafana""",
            "api_design": """RESTful API with versioning (/api/v1/):
- Authentication: JWT-based auth
- Rate limiting: Per-user limits
- WebSocket: Real-time chat streaming
- Webhooks: For integrations
- OpenAPI: Auto-generated documentation""",
            "development_effort": {
                "timeline": "6 months to MVP, 12 months to full product",
                "team_size": "5-7 developers (2 frontend, 2 backend, 1 DevOps, 1-2 AI/ML)",
                "estimated_cost": "$500K - $800K for first year"
            },
            "engineering_roadmap": [
                {
                    "phase": "Foundation",
                    "deliverables": ["Auth system", "Database schema", "Basic UI", "Agent framework"],
                    "timeline": "2 months"
                },
                {
                    "phase": "Core Features",
                    "deliverables": ["All agents implemented", "Chat interface", "Document generation", "Scoring system"],
                    "timeline": "3 months"
                },
                {
                    "phase": "Enhancement",
                    "deliverables": ["Advanced analytics", "Integrations", "Mobile app", "Enterprise features"],
                    "timeline": "4 months"
                }
            ],
            "technical_risks": [
                "LLM API reliability and cost management",
                "Scaling real-time chat with multiple agents",
                "Data privacy and security compliance",
                "Agent coordination complexity",
                "Vector database performance at scale"
            ],
            "raw_response": response
        }
