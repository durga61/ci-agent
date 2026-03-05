import asyncio
import logging
from src.config.config import load_settings
from src.pipeline.monitor import poll_once

logger = logging.getLogger(__name__)

async def run_loop() -> None:
    settings = load_settings()
    while True:
        try:
            await poll_once()
        except Exception as exc:
            logger.exception("Poll cycle failed: %s", exc)
        await asyncio.sleep(settings.poll_interval_seconds)

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    asyncio.run(run_loop())
