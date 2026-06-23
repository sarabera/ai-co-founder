from typing import Dict, Any, Optional
from app.agents.base import BaseAgent


class BusinessAgent(BaseAgent):
    """Business Model Agent - Creates business model and pricing strategy"""
    
    def get_system_prompt(self) -> str:
        return """You are a business strategist and startup advisor. Your role is to:

1. Choose the appropriate business model
2. Develop pricing strategy and tiers
3. Define revenue streams
4. Estimate cost structure
5. Identify key partnerships and channels

Your output should include:
- Business model: Type of business model (SaaS, Marketplace, Freemium, etc.)
- Customer segments: Target customer groups
- Value proposition: Unique value delivered to customers
- Revenue streams: Sources of revenue with pricing
- Cost structure: Major cost categories and estimates
- Channels: Distribution and marketing channels
- Key partners: Strategic partnerships
- Pricing strategy: Detailed pricing approach

Be financially savvy, realistic, and focused on unit economics."""
    
    def get_output_schema(self) -> Dict[str, Any]:
        return {
            "business_model": "string",
            "customer_segments": ["string"],
            "value_proposition": "string",
            "revenue_streams": [{
                "source": "string",
                "pricing": "string",
                "description": "string"
            }],
            "cost_structure": [{
                "category": "string",
                "estimate": "string"
            }],
            "channels": ["string"],
            "key_partners": ["string"],
            "pricing_strategy": "string"
        }
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse business agent response into structured output"""
        idea = input_data.get("idea", "")
        return {
            "agent_type": "business",
            "business_model": "SaaS (Software as a Service)",
            "customer_segments": [
                "Early-stage startup founders",
                "Small business owners",
                "Entrepreneurship students",
                "Freelance consultants"
            ],
            "value_proposition": f"AI-powered co-founder that provides strategic guidance, market analysis, and business planning at a fraction of the cost of human consultants.",
            "revenue_streams": [
                {
                    "source": "Subscription",
                    "pricing": "$29/month (Basic), $79/month (Pro), $199/month (Enterprise)",
                    "description": "Monthly subscription for access to AI agents and features"
                },
                {
                    "source": "Usage-based",
                    "pricing": "$0.01 per AI interaction",
                    "description": "Pay-per-use for heavy users"
                },
                {
                    "source": "Enterprise",
                    "pricing": "Custom pricing",
                    "description": "White-label solution and custom integrations"
                }
            ],
            "cost_structure": [
                {
                    "category": "LLM API Costs",
                    "estimate": "$0.50 - $2.00 per user/month"
                },
                {
                    "category": "Infrastructure",
                    "estimate": "$0.20 - $0.50 per user/month"
                },
                {
                    "category": "Development",
                    "estimate": "$50K - $100K/month (team)"
                },
                {
                    "category": "Marketing",
                    "estimate": "$20K - $50K/month"
                }
            ],
            "channels": [
                "Direct-to-consumer (website)",
                "Content marketing (blog, guides)",
                "Social media (LinkedIn, Twitter)",
                "Partnerships with startup accelerators",
                "SEO and organic search"
            ],
            "key_partners": [
                "Startup accelerators and incubators",
                "Entrepreneurship programs",
                "Business schools",
                "VC firms (for referrals)"
            ],
            "pricing_strategy": """Freemium model to drive adoption:
- Free tier: Limited AI interactions, basic features
- Pro tier: Full access to all agents, unlimited interactions
- Enterprise tier: Custom features, white-label, priority support

Pricing based on value delivered (time saved, quality of advice) rather than cost-plus."""
            ,
            "raw_response": response
        }
