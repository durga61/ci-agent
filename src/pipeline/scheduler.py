import asyncio
from src.config.config import load_settings
from src.pipeline.monitor import poll_once

async def run_loop() -> None:
    settings = load_settings()
    while True:
        await poll_once()
        await asyncio.sleep(settings.poll_interval_seconds)

if __name__ == "__main__":
    asyncio.run(run_loop())
