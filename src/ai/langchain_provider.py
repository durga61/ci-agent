from typing import Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from .interfaces import AIProvider
from .prompts import SYSTEM_PROMPT

class LangChainOpenAIProvider(AIProvider):
    def __init__(self, model: str):
        self._model = model
        self._llm = ChatOpenAI(model=model, temperature=0)

    async def analyze(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=str(payload)),
        ]
        response = await self._llm.ainvoke(messages)

        # Minimal parsing stub. Replace with structured output later.
        return {
            "root_cause": response.content,
            "confidence": 0.5,
            "fix_plan": "TBD",
            "patch": "",
        }
