from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Найти первую игру", callback_data="find_start")],
        [InlineKeyboardButton(text="Жанры для начинающих", callback_data="genres_menu")],
        [InlineKeyboardButton(text="Выбор платформы", callback_data="platforms_menu")],
        [InlineKeyboardButton(text="Топ-10 первых игр", callback_data="top10")],
        [InlineKeyboardButton(text="Как начать играть", callback_data="howto")],
        [InlineKeyboardButton(text="Словарь новичка", callback_data="glossary")],
        [InlineKeyboardButton(text="Материалы", callback_data="materials_menu")],
        [InlineKeyboardButton(text="FAQ", callback_data="faq")],
        [InlineKeyboardButton(text="О боте", callback_data="about")],
    ])


def back_to_main_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")]
    ])


def genres_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Игры с историей", callback_data="genre_narrative")],
        [InlineKeyboardButton(text="Головоломки", callback_data="genre_puzzle")],
        [InlineKeyboardButton(text="Строительство и управление", callback_data="genre_builder")],
        [InlineKeyboardButton(text="Экшен и приключения", callback_data="genre_action")],
        [InlineKeyboardButton(text="Онлайн с друзьями", callback_data="genre_multiplayer")],
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")],
    ])


def platforms_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="ПК", callback_data="platform_pc")],
        [InlineKeyboardButton(text="PlayStation 5", callback_data="platform_ps5")],
        [InlineKeyboardButton(text="Xbox Series X/S", callback_data="platform_xbox")],
        [InlineKeyboardButton(text="Nintendo Switch", callback_data="platform_switch")],
        [InlineKeyboardButton(text="Смартфон", callback_data="platform_mobile")],
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")],
    ])


def materials_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Первые шаги", callback_data="mat_start")],
        [InlineKeyboardButton(text="Топ-10 для начинающих", callback_data="mat_top10")],
        [InlineKeyboardButton(text="Словарь новичка PDF", callback_data="mat_glossary")],
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")],
    ])


def download_start_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Скачать PDF", callback_data="dl_start")],
        [InlineKeyboardButton(text="← Назад", callback_data="materials_menu")],
    ])


def download_top10_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Скачать PDF", callback_data="dl_top10")],
        [InlineKeyboardButton(text="← Назад", callback_data="materials_menu")],
    ])


def download_glossary_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Скачать PDF", callback_data="dl_glossary")],
        [InlineKeyboardButton(text="← Назад", callback_data="materials_menu")],
    ])


def find_hobby_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Кино, сериалы, книги", callback_data="find_hobby_cinema")],
        [InlineKeyboardButton(text="Головоломки и логика", callback_data="find_hobby_puzzles")],
        [InlineKeyboardButton(text="Строить и создавать", callback_data="find_hobby_building")],
        [InlineKeyboardButton(text="Соревноваться и общаться", callback_data="find_hobby_social")],
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")],
    ])


def find_time_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Меньше часа (короткие сессии)", callback_data="find_time_short")],
        [InlineKeyboardButton(text="1-2 часа (стандартно)", callback_data="find_time_medium")],
        [InlineKeyboardButton(text="Несколько часов", callback_data="find_time_long")],
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")],
    ])


def find_result_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Подобрать ещё раз", callback_data="find_start")],
        [InlineKeyboardButton(text="← Назад в меню", callback_data="main_menu")],
    ])
