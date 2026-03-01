from typing import Dict, Any

async def generate_fix(ai_result: Dict[str, Any]) -> Dict[str, Any]:
    # Placeholder: translate AI output into a git patch or PR details.
    return {
        "title": "Fix CI failure",
        "body": ai_result.get("fix_plan", ""),
        "branch": "ci-fix",
        "base": "main",
        "patch": ai_result.get("patch", ""),
    }
