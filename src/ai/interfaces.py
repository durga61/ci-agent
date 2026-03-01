from typing import Protocol, Dict, Any

class AIProvider(Protocol):
    async def analyze(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Returns a dict with keys:
        - root_cause
        - confidence
        - fix_plan
        - patch (optional)
        """
