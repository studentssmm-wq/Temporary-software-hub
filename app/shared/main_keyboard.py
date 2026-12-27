"""Головне меню та меню «Тиждень першокурсника»: єдине місце, де вони збираються."""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.core.config import ADMIN_IDS

MAIN_MENU_TEXT = "📋 Головне меню:\nОберіть потрібний розділ:"
GUEST_MENU_TEXT = "Головне меню. FAQ доступний без реєстрації."
FRESHMAN_MENU_TEXT = "🎉 Тиждень першокурсника"


def home_button() -> InlineKeyboardButton:
    return InlineKeyboardButton(text="🏠 Головне меню", callback_data="main_menu")


def get_freshman_back_kb() -> InlineKeyboardMarkup:
    """Під екранами з «Тижня першокурсника»: повернення в тиждень або в головне меню."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Назад", callback_data="freshman_home")],
        [home_button()]])


def get_main_menu_kb(role: str, telegram_id: int | None = None) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if role == "guest":
        builder.button(text="📝 Зареєструватися", callback_data="main_register")
    builder.button(text="🎉 Тиждень першокурсника", callback_data="freshman_home")
    builder.button(text="🎟 Квитки та події", callback_data="ticket:home")
    builder.button(text="❓ Питання та підтримка", callback_data="support:home")
    builder.button(text="👤 Мій профіль", callback_data="main_profile")
    builder.button(text="🎫 Мої замовлення", callback_data="ticket:orders")
    if role == "admin" or telegram_id in ADMIN_IDS:
        builder.button(text="👑 Адмін-панель", callback_data="main_admin")
    builder.adjust(1)
    return builder.as_markup()


def main_menu(user, telegram_id: int) -> tuple[str, InlineKeyboardMarkup]:
    """Текст і кнопки головного меню; user=None означає гостя."""
    if user:
        return MAIN_MENU_TEXT, get_main_menu_kb(user.user_role, telegram_id)
    return GUEST_MENU_TEXT, get_main_menu_kb("guest", telegram_id)


def get_freshman_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(text="📲 Мій QR-код", callback_data="main_qr")
    builder.button(text="🗺 Мапа подій", callback_data="event_map")
    builder.button(text="📅 Розклад подій", callback_data="event_schedule")
    builder.button(text="🤝 Зустріч із адміністрацією", callback_data="admin_meeting_view")
    builder.button(text="📖 Пісенник", callback_data="user_songs_menu")
    builder.row(
        InlineKeyboardButton(text="📜 Правила заходу", callback_data="event_rules")
    )
    builder.row(
        InlineKeyboardButton(text="🛡 Укриття", callback_data="event_shelter"),
        InlineKeyboardButton(text="🧘‍♀️ Локація стретчингу", callback_data="event_stretching")
    )
    builder.button(
        text="📝 Реєстрація на стретчинг",
        url="https://docs.google.com/forms/d/e/1FAIpQLSfa0hyj5JNJ21O1Hjq4Mz-yHeboymOOL__lNA1WvWFYoHmU3g/viewform"
    )
    builder.button(
        text="🎮 Ігровий Хаб",
        web_app=WebAppInfo(url="https://fortunecookie-seven.vercel.app/")
    )

    builder.adjust(1)

    builder.row(home_button())
    return builder.as_markup()
