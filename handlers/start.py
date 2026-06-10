import os
from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery, FSInputFile
from texts.content import START_TEXT, ABOUT_TEXT, SUPPORT_TEXT
from keyboards.main_kb import main_menu_kb, back_to_main_kb

router = Router()

WELCOME_IMAGE = os.path.join(os.path.dirname(__file__), "..", "assets", "welcome.jpg")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer_photo(
        photo=FSInputFile(WELCOME_IMAGE),
        caption=START_TEXT,
        parse_mode="HTML",
        reply_markup=main_menu_kb(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    help_text = (
        "Первый Уровень - Помощь\n\n"
        "Доступные команды:\n"
        "/start - Главное меню\n"
        "/find - Найти первую игру\n"
        "/genres - Жанры для начинающих\n"
        "/platforms - Выбор платформы\n"
        "/top10 - Топ-10 первых игр\n"
        "/howto - Как начать играть\n"
        "/glossary - Словарь новичка\n"
        "/materials - Скачать материалы\n"
        "/faq - Частые вопросы\n"
        "/about - О боте"
    )
    await message.answer(help_text, parse_mode="HTML", reply_markup=back_to_main_kb())


@router.message(Command("find"))
async def cmd_find(message: Message) -> None:
    from texts.content import FIND_Q1
    from keyboards.main_kb import find_hobby_kb
    await message.answer(FIND_Q1, parse_mode="HTML", reply_markup=find_hobby_kb())


@router.message(Command("genres"))
async def cmd_genres(message: Message) -> None:
    from texts.content import GENRES_MENU_TEXT
    from keyboards.main_kb import genres_menu_kb
    await message.answer(GENRES_MENU_TEXT, parse_mode="HTML", reply_markup=genres_menu_kb())


@router.message(Command("platforms"))
async def cmd_platforms(message: Message) -> None:
    from texts.content import PLATFORMS_MENU_TEXT
    from keyboards.main_kb import platforms_menu_kb
    await message.answer(PLATFORMS_MENU_TEXT, parse_mode="HTML", reply_markup=platforms_menu_kb())


@router.message(Command("top10"))
async def cmd_top10(message: Message) -> None:
    from texts.content import TOP10_TEXT
    await message.answer(TOP10_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())


@router.message(Command("howto"))
async def cmd_howto(message: Message) -> None:
    from texts.content import HOWTO_TEXT
    await message.answer(HOWTO_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())


@router.message(Command("glossary"))
async def cmd_glossary(message: Message) -> None:
    from texts.content import GLOSSARY_TEXT
    await message.answer(GLOSSARY_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())


@router.message(Command("materials"))
async def cmd_materials(message: Message) -> None:
    from texts.content import MATERIALS_MENU_TEXT
    from keyboards.main_kb import materials_menu_kb
    await message.answer(MATERIALS_MENU_TEXT, parse_mode="HTML", reply_markup=materials_menu_kb())


@router.message(Command("faq"))
async def cmd_faq(message: Message) -> None:
    from texts.content import FAQ_TEXT
    await message.answer(FAQ_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())


@router.message(Command("about"))
async def cmd_about(message: Message) -> None:
    await message.answer(ABOUT_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())


@router.callback_query(lambda c: c.data == "main_menu")
async def cb_main_menu(callback: CallbackQuery) -> None:
    await callback.message.answer(START_TEXT, parse_mode="HTML", reply_markup=main_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "about")
async def cb_about(callback: CallbackQuery) -> None:
    await callback.message.answer(ABOUT_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "support")
async def cb_support(callback: CallbackQuery) -> None:
    await callback.message.answer(SUPPORT_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())
    await callback.answer()
