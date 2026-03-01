import asyncio
from typing import Callable, Any

async def retry(fn: Callable[[], Any], attempts: int = 3, delay_seconds: float = 1.0) -> Any:
    last_exc = None
    for _ in range(attempts):
        try:
            return await fn()
        except Exception as exc:
            last_exc = exc
            await asyncio.sleep(delay_seconds)
    raise last_exc
