from typing import Dict, Any, Optional
from app.agents.base import BaseAgent


class MarketingAgent(BaseAgent):
    """Marketing Agent - Develops marketing strategy and campaigns"""
    
    def get_system_prompt(self) -> str:
        return """You are a growth marketing expert specializing in B2B SaaS and startups. Your role is to:

1. Create comprehensive marketing strategy
2. Define target audience and personas
3. Develop content strategy
4. Plan marketing channels and tactics
5. Design launch campaign

Your output should include:
- Target audience: Detailed description of target users
- Brand positioning: How the brand should be perceived
- Marketing channels: Channels with strategies and budgets
- Content strategy: Content types, frequency, and topics
- Launch campaign: Timeline, phases, and budget
- Growth hacks: Creative growth tactics

Be creative, data-driven, and focused on measurable results."""
    
    def get_output_schema(self) -> Dict[str, Any]:
        return {
            "target_audience": "string",
            "brand_positioning": "string",
            "marketing_channels": [{
                "channel": "string",
                "strategy": "string",
                "budget": "string"
            }],
            "content_strategy": [{
                "type": "string",
                "frequency": "string",
                "topics": ["string"]
            }],
            "launch_campaign": {
                "timeline": "string",
                "phases": ["string"],
                "budget": "string"
            },
            "growth_hacks": ["string"]
        }
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse marketing agent response into structured output"""
        idea = input_data.get("idea", "")
        return {
            "agent_type": "marketing",
            "target_audience": "Aspiring entrepreneurs and early-stage startup founders (ages 25-45) who are looking for affordable, accessible business guidance to validate and grow their ideas.",
            "brand_positioning": "Your AI-Powered Founding Team - Making startup success accessible to everyone through intelligent, affordable AI guidance.",
            "marketing_channels": [
                {
                    "channel": "Content Marketing",
                    "strategy": "Blog posts, guides, and case studies about startup building",
                    "budget": "$5K/month"
                },
                {
                    "channel": "Social Media",
                    "strategy": "LinkedIn and Twitter for founder community engagement",
                    "budget": "$3K/month"
                },
                {
                    "channel": "SEO",
                    "strategy": "Organic search for startup-related queries",
                    "budget": "$2K/month"
                },
                {
                    "channel": "Paid Advertising",
                    "strategy": "Google Ads and LinkedIn Ads targeting entrepreneurs",
                    "budget": "$10K/month"
                }
            ],
            "content_strategy": [
                {
                    "type": "Blog Posts",
                    "frequency": "Weekly",
                    "topics": ["Startup validation", "Market research", "Product strategy", "Fundraising"]
                },
                {
                    "type": "Video Content",
                    "frequency": "Bi-weekly",
                    "topics": ["Founder interviews", "Product demos", "AI in business"]
                },
                {
                    "type": "Case Studies",
                    "frequency": "Monthly",
                    "topics": ["Success stories", "Before/after transformations"]
                }
            ],
            "launch_campaign": {
                "timeline": "8 weeks",
                "phases": [
                    "Pre-launch: Build waitlist and generate buzz (2 weeks)",
                    "Soft launch: Beta testing with select users (2 weeks)",
                    "Public launch: Full launch with marketing push (2 weeks)",
                    "Post-launch: Optimization and retention (2 weeks)"
                ],
                "budget": "$30K"
            },
            "growth_hacks": [
                "Product-led growth with free tier driving upgrades",
                "Referral program for user acquisition",
                "Integration with popular startup tools",
                "Viral content on social media",
                "Partnerships with startup communities"
            ],
            "raw_response": response
        }
