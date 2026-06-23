from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage
from app.core.config import settings


class BaseAgent(ABC):
    """Base class for all AI agents"""
    
    def __init__(self, model: Optional[str] = None):
        self.model = model or settings.GEMINI_MODEL
        self.llm = ChatGoogleGenerativeAI(
            model=self.model,
            temperature=0.7,
            google_api_key=settings.GEMINI_API_KEY
        )
        self.agent_type = self.__class__.__name__.lower().replace("agent", "")
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Get the system prompt for this agent"""
        pass
    
    @abstractmethod
    def get_output_schema(self) -> Dict[str, Any]:
        """Get the expected output schema for this agent"""
        pass
    
    async def process(self, input_data: Dict[str, Any], context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process input and return structured output"""
        system_prompt = self.get_system_prompt()
        
        # Format context into prompt if available
        context_str = ""
        if context:
            context_str = f"\n\nContext:\n{self._format_context(context)}"
        
        user_prompt = self._format_input(input_data)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt + context_str)
        ]
        
        response = await self.llm.ainvoke(messages)
        
        # Parse response into structured output
        output = self._parse_response(response.content, input_data)
        
        return output
    
    def _format_input(self, input_data: Dict[str, Any]) -> str:
        """Format input data into a prompt"""
        lines = []
        for key, value in input_data.items():
            lines.append(f"{key}: {value}")
        return "\n".join(lines)
    
    def _format_context(self, context: Dict[str, Any]) -> str:
        """Format context into a readable string"""
        lines = []
        for key, value in context.items():
            if isinstance(value, dict):
                lines.append(f"{key}:")
                for sub_key, sub_value in value.items():
                    lines.append(f"  {sub_key}: {sub_value}")
            else:
                lines.append(f"{key}: {value}")
        return "\n".join(lines)
    
    def _parse_response(self, response: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse the LLM response into structured output"""
        # This is a simple implementation - in production, use structured output
        # with Pydantic models or JSON mode
        return {
            "raw_response": response,
            "agent_type": self.agent_type,
            "input_data": input_data
        }
