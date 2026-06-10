from aiogram import Router
from aiogram.types import CallbackQuery
from texts.content import (
    GENRES_MENU_TEXT, GENRE_NARRATIVE, GENRE_PUZZLE, GENRE_BUILDER, GENRE_ACTION, GENRE_MULTIPLAYER,
    PLATFORMS_MENU_TEXT, PLATFORM_PC, PLATFORM_PS5, PLATFORM_XBOX, PLATFORM_SWITCH, PLATFORM_MOBILE,
    TOP10_TEXT, HOWTO_TEXT, GLOSSARY_TEXT, FAQ_TEXT,
)
from keyboards.main_kb import genres_menu_kb, platforms_menu_kb, back_to_main_kb

router = Router()


@router.callback_query(lambda c: c.data == "genres_menu")
async def cb_genres_menu(callback: CallbackQuery) -> None:
    await callback.message.answer(GENRES_MENU_TEXT, parse_mode="HTML", reply_markup=genres_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "genre_narrative")
async def cb_genre_narrative(callback: CallbackQuery) -> None:
    await callback.message.answer(GENRE_NARRATIVE, parse_mode="HTML", reply_markup=genres_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "genre_puzzle")
async def cb_genre_puzzle(callback: CallbackQuery) -> None:
    await callback.message.answer(GENRE_PUZZLE, parse_mode="HTML", reply_markup=genres_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "genre_builder")
async def cb_genre_builder(callback: CallbackQuery) -> None:
    await callback.message.answer(GENRE_BUILDER, parse_mode="HTML", reply_markup=genres_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "genre_action")
async def cb_genre_action(callback: CallbackQuery) -> None:
    await callback.message.answer(GENRE_ACTION, parse_mode="HTML", reply_markup=genres_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "genre_multiplayer")
async def cb_genre_multiplayer(callback: CallbackQuery) -> None:
    await callback.message.answer(GENRE_MULTIPLAYER, parse_mode="HTML", reply_markup=genres_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "platforms_menu")
async def cb_platforms_menu(callback: CallbackQuery) -> None:
    await callback.message.answer(PLATFORMS_MENU_TEXT, parse_mode="HTML", reply_markup=platforms_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "platform_pc")
async def cb_platform_pc(callback: CallbackQuery) -> None:
    await callback.message.answer(PLATFORM_PC, parse_mode="HTML", reply_markup=platforms_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "platform_ps5")
async def cb_platform_ps5(callback: CallbackQuery) -> None:
    await callback.message.answer(PLATFORM_PS5, parse_mode="HTML", reply_markup=platforms_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "platform_xbox")
async def cb_platform_xbox(callback: CallbackQuery) -> None:
    await callback.message.answer(PLATFORM_XBOX, parse_mode="HTML", reply_markup=platforms_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "platform_switch")
async def cb_platform_switch(callback: CallbackQuery) -> None:
    await callback.message.answer(PLATFORM_SWITCH, parse_mode="HTML", reply_markup=platforms_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "platform_mobile")
async def cb_platform_mobile(callback: CallbackQuery) -> None:
    await callback.message.answer(PLATFORM_MOBILE, parse_mode="HTML", reply_markup=platforms_menu_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "top10")
async def cb_top10(callback: CallbackQuery) -> None:
    await callback.message.answer(TOP10_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "howto")
async def cb_howto(callback: CallbackQuery) -> None:
    await callback.message.answer(HOWTO_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "glossary")
async def cb_glossary(callback: CallbackQuery) -> None:
    await callback.message.answer(GLOSSARY_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data == "faq")
async def cb_faq(callback: CallbackQuery) -> None:
    await callback.message.answer(FAQ_TEXT, parse_mode="HTML", reply_markup=back_to_main_kb())
    await callback.answer()
