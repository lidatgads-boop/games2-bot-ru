import asyncio
import logging
from pathlib import Path
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import load_config
from handlers import start, sections, recommend, materials

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def ensure_pdfs() -> None:
    pdf_dir = Path(__file__).parent / "pdfs"
    needed = ["guide_start_ru.pdf", "top10_games_ru.pdf", "glossary_beginner_ru.pdf"]
    if not all((pdf_dir / f).exists() for f in needed):
        try:
            import create_pdfs
            create_pdfs.create_guide_start()
            create_pdfs.create_top10()
            create_pdfs.create_glossary()
            logger.info("PDFs generated on startup")
        except Exception as exc:
            logger.error("PDF generation failed: %s", exc)


async def main() -> None:
    ensure_pdfs()
    config = load_config()
    bot = Bot(token=config.bot_token)
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_router(start.router)
    dp.include_router(sections.router)
    dp.include_router(recommend.router)
    dp.include_router(materials.router)

    logger.info("Bot started")
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == "__main__":
    asyncio.run(main())
