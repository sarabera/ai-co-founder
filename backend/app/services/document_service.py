from typing import Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.startup import Startup as StartupModel
from app.models.agent_output import AgentOutput as AgentOutputModel
from app.models.document import Document as DocumentModel
from datetime import datetime


class DocumentService:
    """Service for generating and managing documents"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def generate_business_plan(self, startup_id: str) -> Dict[str, Any]:
        """Generate a comprehensive business plan"""
        # Get startup data
        startup = await self._get_startup(startup_id)
        
        # Get agent outputs
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        # Generate business plan
        business_plan = self._format_business_plan(startup, agent_outputs)
        
        # Save document
        document = await self._save_document(
            startup_id=startup_id,
            doc_type="business_plan",
            title=f"Business Plan - {startup.name}",
            content=business_plan,
            format="markdown"
        )
        
        return {
            "document_id": str(document.id),
            "content": business_plan,
            "title": document.title,
            "format": document.format
        }
    
    async def generate_pitch_deck(self, startup_id: str) -> Dict[str, Any]:
        """Generate a pitch deck outline"""
        startup = await self._get_startup(startup_id)
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        pitch_deck = self._format_pitch_deck(startup, agent_outputs)
        
        document = await self._save_document(
            startup_id=startup_id,
            doc_type="pitch_deck",
            title=f"Pitch Deck - {startup.name}",
            content=pitch_deck,
            format="markdown"
        )
        
        return {
            "document_id": str(document.id),
            "content": pitch_deck,
            "title": document.title,
            "format": document.format
        }
    
    async def generate_prd(self, startup_id: str) -> Dict[str, Any]:
        """Generate Product Requirements Document"""
        startup = await self._get_startup(startup_id)
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        prd = self._format_prd(startup, agent_outputs)
        
        document = await self._save_document(
            startup_id=startup_id,
            doc_type="prd",
            title=f"PRD - {startup.name}",
            content=prd,
            format="markdown"
        )
        
        return {
            "document_id": str(document.id),
            "content": prd,
            "title": document.title,
            "format": document.format
        }
    
    async def generate_technical_plan(self, startup_id: str) -> Dict[str, Any]:
        """Generate technical architecture document"""
        startup = await self._get_startup(startup_id)
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        technical_plan = self._format_technical_plan(startup, agent_outputs)
        
        document = await self._save_document(
            startup_id=startup_id,
            doc_type="technical_plan",
            title=f"Technical Plan - {startup.name}",
            content=technical_plan,
            format="markdown"
        )
        
        return {
            "document_id": str(document.id),
            "content": technical_plan,
            "title": document.title,
            "format": document.format
        }
    
    async def generate_marketing_plan(self, startup_id: str) -> Dict[str, Any]:
        """Generate marketing strategy document"""
        startup = await self._get_startup(startup_id)
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        marketing_plan = self._format_marketing_plan(startup, agent_outputs)
        
        document = await self._save_document(
            startup_id=startup_id,
            doc_type="marketing_plan",
            title=f"Marketing Plan - {startup.name}",
            content=marketing_plan,
            format="markdown"
        )
        
        return {
            "document_id": str(document.id),
            "content": marketing_plan,
            "title": document.title,
            "format": document.format
        }
    
    async def generate_investor_summary(self, startup_id: str) -> Dict[str, Any]:
        """Generate investor summary document"""
        startup = await self._get_startup(startup_id)
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        investor_summary = self._format_investor_summary(startup, agent_outputs)
        
        document = await self._save_document(
            startup_id=startup_id,
            doc_type="investor_summary",
            title=f"Investor Summary - {startup.name}",
            content=investor_summary,
            format="markdown"
        )
        
        return {
            "document_id": str(document.id),
            "content": investor_summary,
            "title": document.title,
            "format": document.format
        }
    
    async def get_documents(self, startup_id: str) -> list:
        """Get all documents for a startup"""
        result = await self.db.execute(
            select(DocumentModel)
            .where(DocumentModel.startup_id == startup_id)
            .order_by(DocumentModel.created_at.desc())
        )
        documents = result.scalars().all()
        
        return [
            {
                "id": str(doc.id),
                "doc_type": doc.doc_type,
                "title": doc.title,
                "format": doc.format,
                "created_at": doc.created_at.isoformat()
            }
            for doc in documents
        ]
    
    async def get_document(self, document_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific document"""
        result = await self.db.execute(
            select(DocumentModel).where(DocumentModel.id == document_id)
        )
        document = result.scalar_one_or_none()
        
        if not document:
            return None
        
        return {
            "id": str(document.id),
            "doc_type": document.doc_type,
            "title": document.title,
            "content": document.content,
            "format": document.format,
            "created_at": document.created_at.isoformat()
        }
    
    async def _get_startup(self, startup_id: str) -> StartupModel:
        """Get startup from database"""
        result = await self.db.execute(
            select(StartupModel).where(StartupModel.id == startup_id)
        )
        startup = result.scalar_one_or_none()
        
        if not startup:
            raise ValueError(f"Startup not found: {startup_id}")
        
        return startup
    
    async def _get_all_agent_outputs(self, startup_id: str) -> Dict[str, Any]:
        """Get all agent outputs for a startup"""
        result = await self.db.execute(
            select(AgentOutputModel)
            .where(AgentOutputModel.startup_id == startup_id)
        )
        outputs = result.scalars().all()
        
        return {
            output.agent_type: output.content
            for output in outputs
        }
    
    async def _save_document(
        self,
        startup_id: str,
        doc_type: str,
        title: str,
        content: str,
        format: str
    ) -> DocumentModel:
        """Save document to database"""
        document = DocumentModel(
            startup_id=startup_id,
            doc_type=doc_type,
            title=title,
            content=content,
            format=format
        )
        
        self.db.add(document)
        await self.db.commit()
        await self.db.refresh(document)
        
        return document
    
    def _format_business_plan(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> str:
        """Format business plan from agent outputs"""
        ceo = agent_outputs.get("ceo", {})
        market = agent_outputs.get("market", {})
        business = agent_outputs.get("business", {})
        product = agent_outputs.get("product", {})
        
        plan = f"""# Business Plan: {startup.name}

## Executive Summary

{startup.idea}

**Vision:** {ceo.get('vision', 'To be defined')}
**Mission:** {ceo.get('mission', 'To be defined')}

## Company Overview

### Vision Statement
{ceo.get('vision', 'To be defined')}

### Mission Statement
{ceo.get('mission', 'To be defined')}

### Strategic Goals
"""
        for goal in ceo.get('goals', []):
            plan += f"- **{goal.get('title', 'Goal')}** ({goal.get('priority', 'medium')} priority): {goal.get('description', '')}\n"
        
        plan += f"""
## Market Analysis

### Industry
{market.get('industry', 'Technology')}

### Market Size
- **TAM (Total Addressable Market):** {market.get('market_size', {}).get('tam', 'N/A')}
- **SAM (Serviceable Addressable Market):** {market.get('market_size', {}).get('sam', 'N/A')}
- **SOM (Serviceable Obtainable Market):** {market.get('market_size', {}).get('som', 'N/A')}

### Target Customers
"""
        for customer in market.get('target_customers', []):
            plan += f"- **{customer.get('segment', 'Segment')}**: {customer.get('description', '')} ({customer.get('size', 'N/A')})\n"
        
        plan += f"""
### Market Opportunity
{market.get('market_opportunity', 'To be defined')}

### Competitive Landscape
"""
        for competitor in market.get('competitors', []):
            plan += f"- **{competitor.get('name', 'Competitor')}**\n"
            plan += f"  - Strengths: {', '.join(competitor.get('strengths', []))}\n"
            plan += f"  - Weaknesses: {', '.join(competitor.get('weaknesses', []))}\n"
        
        plan += f"""
### Competitive Advantages
"""
        for advantage in market.get('competitive_advantages', []):
            plan += f"- {advantage}\n"
        
        plan += f"""
## Product & Service

### MVP Features
"""
        for feature in product.get('mvp_features', []):
            plan += f"- **{feature.get('name', 'Feature')}** ({feature.get('priority', 'medium')}): {feature.get('description', '')}\n"
        
        plan += f"""
### User Stories
"""
        for story in product.get('user_stories', []):
            plan += f"- As a {story.get('as_a', 'user')}, I want {story.get('i_want', 'action')}, so that {story.get('so_that', 'benefit')}.\n"
        
        plan += f"""
## Business Model

### Business Model Type
{business.get('business_model', 'SaaS')}

### Revenue Streams
"""
        for stream in business.get('revenue_streams', []):
            plan += f"- **{stream.get('source', 'Source')}**: {stream.get('pricing', 'Pricing')} - {stream.get('description', '')}\n"
        
        plan += f"""
### Pricing Strategy
{business.get('pricing_strategy', 'To be defined')}

### Cost Structure
"""
        for cost in business.get('cost_structure', []):
            plan += f"- **{cost.get('category', 'Category')}**: {cost.get('estimate', 'N/A')}\n"
        
        plan += f"""
## Go-to-Market Strategy

### Marketing Channels
"""
        for channel in business.get('channels', []):
            plan += f"- {channel}\n"
        
        plan += f"""
## Strategic Roadmap

"""
        for phase in ceo.get('strategic_roadmap', []):
            plan += f"### {phase.get('phase', 'Phase')}\n"
            plan += f"- Timeline: {phase.get('timeline', 'TBD')}\n"
            plan += "- Objectives:\n"
            for objective in phase.get('objectives', []):
                plan += f"  - {objective}\n"
        
        plan += f"""
## Key Recommendations

"""
        for rec in ceo.get('recommendations', []):
            plan += f"- {rec}\n"
        
        plan += f"""
---
*Generated by AI Startup Co-Founder on {datetime.utcnow().strftime('%Y-%m-%d')}*
"""
        return plan
    
    def _format_pitch_deck(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> str:
        """Format pitch deck outline"""
        ceo = agent_outputs.get("ceo", {})
        market = agent_outputs.get("market", {})
        business = agent_outputs.get("business", {})
        
        deck = f"""# Pitch Deck: {startup.name}

## Slide 1: Title Slide

**{startup.name}**
{startup.idea}

---

## Slide 2: Problem

What problem are we solving?

- [Describe the pain point]
- [Current solutions and their limitations]
- [Market gap]

---

## Slide 3: Solution

Our solution:

{startup.idea}

**Key Value Proposition:** {business.get('value_proposition', 'To be defined')}

---

## Slide 4: Market Opportunity

### Market Size
- **TAM:** {market.get('market_size', {}).get('tam', 'N/A')}
- **SAM:** {market.get('market_size', {}).get('sam', 'N/A')}
- **SOM:** {market.get('market_size', {}).get('som', 'N/A')}

### Target Market
"""
        for customer in market.get('target_customers', [])[:2]:
            deck += f"- {customer.get('segment', 'Segment')}: {customer.get('description', '')}\n"
        
        deck += f"""
---

## Slide 5: Product

### MVP Features
"""
        for feature in agent_outputs.get("product", {}).get("mvp_features", [])[:4]:
            deck += f"- {feature.get('name', 'Feature')}: {feature.get('description', '')}\n"
        
        deck += f"""
---

## Slide 6: Business Model

**Model:** {business.get('business_model', 'SaaS')}

### Revenue Streams
"""
        for stream in business.get('revenue_streams', [])[:2]:
            deck += f"- {stream.get('source', 'Source')}: {stream.get('pricing', 'Pricing')}\n"
        
        deck += f"""
---

## Slide 7: Competitive Advantage

### Why Us?
"""
        for advantage in market.get('competitive_advantages', [])[:3]:
            deck += f"- {advantage}\n"
        
        deck += f"""
---

## Slide 8: Go-to-Market Strategy

### Channels
"""
        for channel in business.get('channels', [])[:3]:
            deck += f"- {channel}\n"
        
        deck += f"""
---

## Slide 9: Team

[Add team information]

---

## Slide 10: Financials

### Funding Ask
[Amount needed]

### Use of Funds
- Product Development: [X]%
- Marketing: [X]%
- Operations: [X]%

---

## Slide 11: Roadmap

### Phase 1: Validation
{ceo.get('strategic_roadmap', [{}])[0].get('timeline', '3 months')}

### Phase 2: Development
{ceo.get('strategic_roadmap', [{}])[1].get('timeline', '6 months') if len(ceo.get('strategic_roadmap', [])) > 1 else '6 months'}

### Phase 3: Launch
{ceo.get('strategic_roadmap', [{}])[2].get('timeline', '3 months') if len(ceo.get('strategic_roadmap', [])) > 2 else '3 months'}

---

## Slide 12: Contact

**Thank You**

[Contact Information]
[Website]
[Email]

---
*Generated by AI Startup Co-Founder*
"""
        return deck
    
    def _format_prd(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> str:
        """Format Product Requirements Document"""
        product = agent_outputs.get("product", {})
        ceo = agent_outputs.get("ceo", {})
        
        prd = f"""# Product Requirements Document: {startup.name}

## Document Information
- **Product:** {startup.name}
- **Version:** 1.0
- **Date:** {datetime.utcnow().strftime('%Y-%m-%d')}
- **Status:** Draft

## 1. Introduction

### 1.1 Purpose
This document outlines the product requirements for {startup.name}.

### 1.2 Product Vision
{ceo.get('vision', 'To be defined')}

### 1.3 Product Goals
"""
        for goal in ceo.get('goals', []):
            prd += f"- {goal.get('title', 'Goal')}: {goal.get('description', '')}\n"
        
        prd += f"""
## 2. User Personas

### 2.1 Primary Users
- Early-stage startup founders
- Small business owners
- Entrepreneurs seeking guidance

### 2.2 User Needs
- Affordable business advice
- Quick access to strategic guidance
- Actionable recommendations

## 3. Functional Requirements

### 3.1 MVP Features (Priority: High)
"""
        for feature in product.get('mvp_features', []):
            if feature.get('priority') == 'high':
                prd += f"\n#### {feature.get('name', 'Feature')}\n"
                prd += f"- **Description:** {feature.get('description', '')}\n"
                prd += f"- **Effort:** {feature.get('effort', 'TBD')}\n"
        
        prd += f"""
### 3.2 Secondary Features (Priority: Medium)
"""
        for feature in product.get('mvp_features', []):
            if feature.get('priority') == 'medium':
                prd += f"\n#### {feature.get('name', 'Feature')}\n"
                prd += f"- **Description:** {feature.get('description', '')}\n"
                prd += f"- **Effort:** {feature.get('effort', 'TBD')}\n"
        
        prd += f"""
## 4. User Stories

"""
        for story in product.get('user_stories', []):
            prd += f"### {story.get('as_a', 'User')} Story\n"
            prd += f"**As a** {story.get('as_a', 'user')},\n"
            prd += f"**I want** {story.get('i_want', 'action')},\n"
            prd += f"**So that** {story.get('so_that', 'benefit')}.\n\n"
        
        prd += f"""
## 5. User Flow

{product.get('user_flow', 'To be defined')}

## 6. Technical Requirements

"""
        for req in product.get('technical_requirements', []):
            prd += f"- {req}\n"
        
        prd += f"""
## 7. Non-Functional Requirements

### 7.1 Performance
- Response time < 2s for AI responses
- Support 1000 concurrent users

### 7.2 Security
- User authentication required
- Data encryption at rest and in transit
- GDPR compliance

### 7.3 Scalability
- Horizontal scaling capability
- Database connection pooling

## 8. Future Features

"""
        for feature in product.get('future_features', []):
            prd += f"- {feature}\n"
        
        prd += f"""
## 9. Success Metrics

- User registration rate
- Active user retention (7-day, 30-day)
- AI agent usage frequency
- Document generation rate

---
*Generated by AI Startup Co-Founder*
"""
        return prd
    
    def _format_technical_plan(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> str:
        """Format technical architecture document"""
        technical = agent_outputs.get("technical", {})
        stack = technical.get('technology_stack', {})
        
        plan = f"""# Technical Architecture Plan: {startup.name}

## 1. Technology Stack

### 1.1 Frontend
- **Framework:** {stack.get('frontend', {}).get('framework', 'Next.js')}
- **Language:** {stack.get('frontend', {}).get('language', 'TypeScript')}
- **Styling:** {stack.get('frontend', {}).get('styling', 'Tailwind CSS')}

### 1.2 Backend
- **Framework:** {stack.get('backend', {}).get('framework', 'FastAPI')}
- **Language:** {stack.get('backend', {}).get('language', 'Python')}

### 1.3 Database
- **Primary:** {stack.get('database', {}).get('primary', 'PostgreSQL')}
- **Cache:** {stack.get('database', {}).get('cache', 'Redis')}
- **Vector DB:** ChromaDB

### 1.4 Infrastructure
- **Hosting:** {stack.get('infrastructure', {}).get('hosting', 'AWS/GCP/Azure')}
- **CI/CD:** {stack.get('infrastructure', {}).get('ci_cd', 'GitHub Actions')}

## 2. System Architecture

{technical.get('system_architecture', 'To be defined')}

## 3. API Design

{technical.get('api_design', 'To be defined')}

## 4. Development Effort

### Timeline
{technical.get('development_effort', {}).get('timeline', '6 months')}

### Team Size
{technical.get('development_effort', {}).get('team_size', '5-7 developers')}

### Estimated Cost
{technical.get('development_effort', {}).get('estimated_cost', '$500K - $800K')}

## 5. Engineering Roadmap

"""
        for phase in technical.get('engineering_roadmap', []):
            plan += f"### {phase.get('phase', 'Phase')}\n"
            plan += f"- **Timeline:** {phase.get('timeline', 'TBD')}\n"
            plan += "- **Deliverables:**\n"
            for deliverable in phase.get('deliverables', []):
                plan += f"  - {deliverable}\n"
            plan += "\n"
        
        plan += f"""
## 6. Technical Risks

"""
        for risk in technical.get('technical_risks', []):
            plan += f"- {risk}\n"
        
        plan += f"""
## 7. Deployment Strategy

### Development
- Local development with Docker Compose
- Feature branch workflow
- Automated testing on PR

### Staging
- Staging environment for testing
- Mirror production configuration
- Load testing before deployment

### Production
- Blue-green deployment
- Database backups daily
- Monitoring and alerting

## 8. Monitoring & Logging

- Application metrics (Prometheus)
- Log aggregation (ELK Stack)
- Error tracking (Sentry)
- Performance monitoring (APM)

---
*Generated by AI Startup Co-Founder*
"""
        return plan
    
    def _format_marketing_plan(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> str:
        """Format marketing strategy document"""
        marketing = agent_outputs.get("marketing", {})
        
        plan = f"""# Marketing Strategy: {startup.name}

## 1. Target Audience

{marketing.get('target_audience', 'To be defined')}

## 2. Brand Positioning

{marketing.get('brand_positioning', 'To be defined')}

## 3. Marketing Channels

"""
        for channel in marketing.get('marketing_channels', []):
            plan += f"### {channel.get('channel', 'Channel')}\n"
            plan += f"- **Strategy:** {channel.get('strategy', 'To be defined')}\n"
            plan += f"- **Budget:** {channel.get('budget', 'TBD')}\n\n"
        
        plan += f"""
## 4. Content Strategy

"""
        for content in marketing.get('content_strategy', []):
            plan += f"### {content.get('type', 'Content Type')}\n"
            plan += f"- **Frequency:** {content.get('frequency', 'TBD')}\n"
            plan += f"- **Topics:** {', '.join(content.get('topics', []))}\n\n"
        
        plan += f"""
## 5. Launch Campaign

### Timeline
{marketing.get('launch_campaign', {}).get('timeline', '8 weeks')}

### Budget
{marketing.get('launch_campaign', {}).get('budget', '$30K')}

### Phases
"""
        for phase in marketing.get('launch_campaign', {}).get('phases', []):
            plan += f"- {phase}\n"
        
        plan += f"""
## 6. Growth Hacks

"""
        for hack in marketing.get('growth_hacks', []):
            plan += f"- {hack}\n"
        
        plan += f"""
## 7. Key Metrics

- Customer Acquisition Cost (CAC)
- Lifetime Value (LTV)
- Conversion Rate
- Churn Rate
- Monthly Active Users (MAU)

---
*Generated by AI Startup Co-Founder*
"""
        return plan
    
    def _format_investor_summary(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> str:
        """Format investor summary document"""
        ceo = agent_outputs.get("ceo", {})
        market = agent_outputs.get("market", {})
        business = agent_outputs.get("business", {})
        
        summary = f"""# Investor Summary: {startup.name}

## Executive Summary

**{startup.name}** is {startup.idea}

### Vision
{ceo.get('vision', 'To be defined')}

### Mission
{ceo.get('mission', 'To be defined')}

## Market Opportunity

### Market Size
- **TAM:** {market.get('market_size', {}).get('tam', 'N/A')}
- **SAM:** {market.get('market_size', {}).get('sam', 'N/A')}
- **SOM:** {market.get('market_size', {}).get('som', 'N/A')}

### Market Opportunity
{market.get('market_opportunity', 'To be defined')}

## Solution

### Value Proposition
{business.get('value_proposition', 'To be defined')}

### Competitive Advantages
"""
        for advantage in market.get('competitive_advantages', [])[:3]:
            summary += f"- {advantage}\n"
        
        summary += f"""
## Business Model

### Model
{business.get('business_model', 'SaaS')}

### Revenue Streams
"""
        for stream in business.get('revenue_streams', [])[:2]:
            summary += f"- {stream.get('source', 'Source')}: {stream.get('pricing', 'Pricing')}\n"
        
        summary += f"""
## Traction

[Add traction metrics]
- Users: [Number]
- Revenue: [Amount]
- Growth Rate: [Percentage]

## Team

[Add team information]
- Founders: [Names and backgrounds]
- Key Hires: [Names and roles]

## Funding Ask

### Amount
[Amount requested]

### Use of Funds
- Product Development: [X]%
- Marketing: [X]%
- Team: [X]%
- Operations: [X]%

## Milestones

"""
        for phase in ceo.get('strategic_roadmap', [])[:3]:
            summary += f"### {phase.get('phase', 'Phase')}\n"
            summary += f"- Timeline: {phase.get('timeline', 'TBD')}\n"
            summary += "- Key Objectives:\n"
            for objective in phase.get('objectives', [])[:2]:
                summary += f"  - {objective}\n"
            summary += "\n"
        
        summary += f"""
## Contact

**{startup.name}**
[Contact Information]
[Email]
[Website]

---
*Generated by AI Startup Co-Founder*
"""
        return summary
