import logging
from pathlib import Path
from aiogram import Router
from aiogram.types import CallbackQuery, FSInputFile
from texts.content import MATERIALS_MENU_TEXT, MATERIALS_START_TEXT, MATERIALS_TOP10_TEXT, MATERIALS_GLOSSARY_TEXT
from keyboards.main_kb import materials_menu_kb, download_start_kb, download_top10_kb, download_glossary_kb

router = Router()
logger = logging.getLogger(__name__)
PDF_DIR = Path(__file__).parent.parent / "pdfs"


@router.callback_query(lambda c: c.data == "materials_menu")
async def cb_materials_menu(callback: CallbackQuery) -> None:
    await callback.message.answer(MATERIALS_MENU_TEXT, parse_mode="HTML", reply_markup=materials_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "mat_start")
async def cb_mat_start(callback: CallbackQuery) -> None:
    await callback.message.answer(MATERIALS_START_TEXT, parse_mode="HTML", reply_markup=download_start_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "mat_top10")
async def cb_mat_top10(callback: CallbackQuery) -> None:
    await callback.message.answer(MATERIALS_TOP10_TEXT, parse_mode="HTML", reply_markup=download_top10_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "mat_glossary")
async def cb_mat_glossary(callback: CallbackQuery) -> None:
    await callback.message.answer(MATERIALS_GLOSSARY_TEXT, parse_mode="HTML", reply_markup=download_glossary_kb())
    await callback.answer()


async def _send_pdf(callback: CallbackQuery, filename: str, caption: str) -> None:
    pdf_path = PDF_DIR / filename
    if not pdf_path.exists():
        await callback.answer("Файл временно недоступен. Попробуйте позже.", show_alert=True)
        logger.error("PDF not found: %s", pdf_path)
        return
    doc = FSInputFile(str(pdf_path))
    await callback.message.answer_document(doc, caption=caption, parse_mode="HTML")
    await callback.answer()


@router.callback_query(lambda c: c.data == "dl_start")
async def cb_dl_start(callback: CallbackQuery) -> None:
    await _send_pdf(callback, "guide_start_ru.pdf",
                    "Первые шаги в мире игр\n\n<i>Только для ознакомительных целей.</i>")


@router.callback_query(lambda c: c.data == "dl_top10")
async def cb_dl_top10(callback: CallbackQuery) -> None:
    await _send_pdf(callback, "top10_games_ru.pdf",
                    "Топ-10 игр для начинающих\n\n<i>Только для ознакомительных целей.</i>")


@router.callback_query(lambda c: c.data == "dl_glossary")
async def cb_dl_glossary(callback: CallbackQuery) -> None:
    await _send_pdf(callback, "glossary_beginner_ru.pdf",
                    "Словарь новичка\n\n<i>Только для ознакомительных целей.</i>")
