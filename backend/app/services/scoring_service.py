from typing import Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.startup import Startup as StartupModel
from app.models.agent_output import AgentOutput as AgentOutputModel
from app.models.startup_score import StartupScore as StartupScoreModel
from datetime import datetime


class ScoringService:
    """Service for calculating and managing startup scores"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def calculate_startup_score(self, startup_id: str) -> Dict[str, Any]:
        """Calculate comprehensive startup score"""
        # Get startup data
        startup = await self._get_startup(startup_id)
        
        # Get agent outputs
        agent_outputs = await self._get_all_agent_outputs(startup_id)
        
        # Calculate individual scores
        idea_score = self._calculate_idea_score(startup, agent_outputs)
        market_score = self._calculate_market_score(agent_outputs)
        competition_score = self._calculate_competition_score(agent_outputs)
        execution_score = self._calculate_execution_score(agent_outputs)
        investment_score = self._calculate_investment_score(agent_outputs)
        
        # Calculate overall score (weighted average)
        overall_score = (
            idea_score * 0.20 +
            market_score * 0.25 +
            competition_score * 0.20 +
            execution_score * 0.20 +
            investment_score * 0.15
        )
        
        overall_score = round(overall_score)
        
        # Generate analysis
        analysis = self._generate_analysis(
            idea_score,
            market_score,
            competition_score,
            execution_score,
            investment_score,
            overall_score,
            agent_outputs
        )
        
        # Save score to database
        await self._save_score(
            startup_id=startup_id,
            idea_score=idea_score,
            market_score=market_score,
            competition_score=competition_score,
            execution_score=execution_score,
            investment_score=investment_score,
            overall_score=overall_score,
            analysis=analysis
        )
        
        return {
            "idea_score": idea_score,
            "market_score": market_score,
            "competition_score": competition_score,
            "execution_score": execution_score,
            "investment_score": investment_score,
            "overall_score": overall_score,
            "analysis": analysis
        }
    
    async def get_score(self, startup_id: str) -> Optional[Dict[str, Any]]:
        """Get existing score for a startup"""
        result = await self.db.execute(
            select(StartupScoreModel).where(StartupScoreModel.startup_id == startup_id)
        )
        score = result.scalar_one_or_none()
        
        if not score:
            return None
        
        return {
            "idea_score": score.idea_score,
            "market_score": score.market_score,
            "competition_score": score.competition_score,
            "execution_score": score.execution_score,
            "investment_score": score.investment_score,
            "overall_score": score.overall_score,
            "analysis": score.analysis,
            "created_at": score.created_at.isoformat(),
            "updated_at": score.updated_at.isoformat()
        }
    
    def _calculate_idea_score(self, startup: StartupModel, agent_outputs: Dict[str, Any]) -> int:
        """Calculate idea quality score (0-100)"""
        score = 50  # Base score
        
        ceo = agent_outputs.get("ceo", {})
        
        # Check for clear vision and mission
        if ceo.get("vision") and len(ceo.get("vision", "")) > 20:
            score += 15
        if ceo.get("mission") and len(ceo.get("mission", "")) > 20:
            score += 10
        
        # Check for strategic goals
        goals = ceo.get("goals", [])
        if len(goals) >= 3:
            score += 10
        if len(goals) >= 5:
            score += 5
        
        # Check idea clarity
        if startup.idea and len(startup.idea) > 50:
            score += 10
        
        return min(score, 100)
    
    def _calculate_market_score(self, agent_outputs: Dict[str, Any]) -> int:
        """Calculate market opportunity score (0-100)"""
        score = 50  # Base score
        
        market = agent_outputs.get("market", {})
        
        # Check market size
        market_size = market.get("market_size", {})
        if market_size.get("tam"):
            score += 15
        if market_size.get("sam"):
            score += 10
        if market_size.get("som"):
            score += 5
        
        # Check target customers
        target_customers = market.get("target_customers", [])
        if len(target_customers) >= 2:
            score += 10
        if len(target_customers) >= 3:
            score += 5
        
        # Check competitive advantages
        competitive_advantages = market.get("competitive_advantages", [])
        if len(competitive_advantages) >= 3:
            score += 10
        if len(competitive_advantages) >= 5:
            score += 5
        
        return min(score, 100)
    
    def _calculate_competition_score(self, agent_outputs: Dict[str, Any]) -> int:
        """Calculate competitive position score (0-100)"""
        score = 50  # Base score
        
        market = agent_outputs.get("market", {})
        
        # Check competitive advantages
        competitive_advantages = market.get("competitive_advantages", [])
        if len(competitive_advantages) >= 2:
            score += 15
        if len(competitive_advantages) >= 4:
            score += 10
        
        # Check number of competitors (fewer is generally better for differentiation)
        competitors = market.get("competitors", [])
        if len(competitors) <= 3:
            score += 10
        elif len(competitors) <= 5:
            score += 5
        
        # Check for market opportunity
        if market.get("market_opportunity"):
            score += 10
        
        return min(score, 100)
    
    def _calculate_execution_score(self, agent_outputs: Dict[str, Any]) -> int:
        """Calculate execution feasibility score (0-100)"""
        score = 50  # Base score
        
        product = agent_outputs.get("product", {})
        technical = agent_outputs.get("technical", {})
        
        # Check MVP features
        mvp_features = product.get("mvp_features", [])
        if len(mvp_features) >= 3:
            score += 10
        if len(mvp_features) >= 5:
            score += 5
        
        # Check user stories
        user_stories = product.get("user_stories", [])
        if len(user_stories) >= 3:
            score += 10
        
        # Check technical roadmap
        engineering_roadmap = technical.get("engineering_roadmap", [])
        if len(engineering_roadmap) >= 2:
            score += 10
        if len(engineering_roadmap) >= 3:
            score += 5
        
        # Check technical requirements
        technical_requirements = product.get("technical_requirements", [])
        if len(technical_requirements) >= 3:
            score += 10
        
        return min(score, 100)
    
    def _calculate_investment_score(self, agent_outputs: Dict[str, Any]) -> int:
        """Calculate investment potential score (0-100)"""
        score = 50  # Base score
        
        business = agent_outputs.get("business", {})
        market = agent_outputs.get("market", {})
        
        # Check revenue streams
        revenue_streams = business.get("revenue_streams", [])
        if len(revenue_streams) >= 2:
            score += 15
        if len(revenue_streams) >= 3:
            score += 10
        
        # Check business model
        if business.get("business_model") in ["SaaS", "Marketplace", "Freemium"]:
            score += 10
        
        # Check market size for investment potential
        market_size = market.get("market_size", {})
        if market_size.get("tam") and "B" in market_size.get("tam", ""):
            score += 10
        
        # Check pricing strategy
        if business.get("pricing_strategy"):
            score += 5
        
        return min(score, 100)
    
    def _generate_analysis(
        self,
        idea_score: int,
        market_score: int,
        competition_score: int,
        execution_score: int,
        investment_score: int,
        overall_score: int,
        agent_outputs: Dict[str, Any]
    ) -> str:
        """Generate analysis text for the score"""
        analysis_parts = []
        
        # Overall assessment
        if overall_score >= 80:
            analysis_parts.append("Your startup has excellent potential across all dimensions. The idea is well-defined, the market opportunity is significant, and execution appears feasible.")
        elif overall_score >= 60:
            analysis_parts.append("Your startup shows good potential with some areas for improvement. Focus on strengthening the weaker areas identified below.")
        elif overall_score >= 40:
            analysis_parts.append("Your startup has moderate potential. Significant improvements are needed in several key areas before seeking investment.")
        else:
            analysis_parts.append("Your startup needs substantial refinement before it's ready for investment. Consider pivoting or significantly improving the core concept.")
        
        # Specific recommendations
        analysis_parts.append("\n\n**Score Breakdown:**")
        analysis_parts.append(f"- Idea Quality: {idea_score}/100")
        analysis_parts.append(f"- Market Opportunity: {market_score}/100")
        analysis_parts.append(f"- Competitive Position: {competition_score}/100")
        analysis_parts.append(f"- Execution Feasibility: {execution_score}/100")
        analysis_parts.append(f"- Investment Potential: {investment_score}/100")
        
        # Recommendations based on lowest scores
        scores = {
            "Idea Quality": idea_score,
            "Market Opportunity": market_score,
            "Competitive Position": competition_score,
            "Execution Feasibility": execution_score,
            "Investment Potential": investment_score
        }
        
        lowest_areas = sorted(scores.items(), key=lambda x: x[1])[:2]
        
        analysis_parts.append("\n\n**Areas for Improvement:**")
        for area, score in lowest_areas:
            if score < 70:
                if area == "Idea Quality":
                    analysis_parts.append(f"- {area}: Clarify your vision and mission, define specific goals, and ensure your idea is well-articulated.")
                elif area == "Market Opportunity":
                    analysis_parts.append(f"- {area}: Conduct deeper market research, validate customer segments, and quantify market size more precisely.")
                elif area == "Competitive Position":
                    analysis_parts.append(f"- {area}: Identify and strengthen your unique value proposition, differentiate from competitors more clearly.")
                elif area == "Execution Feasibility":
                    analysis_parts.append(f"- {area}: Develop a more detailed product roadmap, define clear technical requirements, and assess resource needs.")
                elif area == "Investment Potential":
                    analysis_parts.append(f"- {area}: Develop a clearer monetization strategy, define revenue models, and create financial projections.")
        
        # Strengths based on highest scores
        highest_areas = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:2]
        
        analysis_parts.append("\n\n**Key Strengths:**")
        for area, score in highest_areas:
            if score >= 70:
                analysis_parts.append(f"- {area}: Strong performance in this area indicates a solid foundation.")
        
        return "\n".join(analysis_parts)
    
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
    
    async def _save_score(
        self,
        startup_id: str,
        idea_score: int,
        market_score: int,
        competition_score: int,
        execution_score: int,
        investment_score: int,
        overall_score: int,
        analysis: str
    ) -> StartupScoreModel:
        """Save score to database"""
        # Check if score already exists
        result = await self.db.execute(
            select(StartupScoreModel).where(StartupScoreModel.startup_id == startup_id)
        )
        existing_score = result.scalar_one_or_none()
        
        if existing_score:
            # Update existing score
            existing_score.idea_score = idea_score
            existing_score.market_score = market_score
            existing_score.competition_score = competition_score
            existing_score.execution_score = execution_score
            existing_score.investment_score = investment_score
            existing_score.overall_score = overall_score
            existing_score.analysis = analysis
            existing_score.updated_at = datetime.utcnow()
            
            await self.db.commit()
            await self.db.refresh(existing_score)
            
            return existing_score
        else:
            # Create new score
            score = StartupScoreModel(
                startup_id=startup_id,
                idea_score=idea_score,
                market_score=market_score,
                competition_score=competition_score,
                execution_score=execution_score,
                investment_score=investment_score,
                overall_score=overall_score,
                analysis=analysis
            )
            
            self.db.add(score)
            await self.db.commit()
            await self.db.refresh(score)
            
            return score
