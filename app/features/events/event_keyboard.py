from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_schedule_days_user_kb(days: list[int]) -> InlineKeyboardMarkup:
    """Клавіатура для вибору дня"""
    builder = InlineKeyboardBuilder()
    for d in days:
        builder.button(text=f"{d} число", callback_data=f"show_day_{d}")

    builder.adjust(3)
    builder.row(InlineKeyboardButton(
        text="🔙 Назад", callback_data="freshman_home"))
    return builder.as_markup()


def get_schedule_pagination_kb(day: int, current_index: int, total: int) -> InlineKeyboardMarkup:
    """Клавіатура для гортання картинок"""
    builder = InlineKeyboardBuilder()


    if total > 1:

        prev_idx = current_index - 1 if current_index > 0 else total - 1
        next_idx = current_index + 1 if current_index < total - 1 else 0

        builder.row(
            InlineKeyboardButton(
                text="⬅️", callback_data=f"sched_page_{day}_{prev_idx}"),
            InlineKeyboardButton(
                text=f"{current_index + 1} / {total}", callback_data="ignore"),
            InlineKeyboardButton(
                text="➡️", callback_data=f"sched_page_{day}_{next_idx}")
        )

    if day == 0:  # зустріч з адміністрацією не входить у список днів
        builder.row(InlineKeyboardButton(text="🔙 Назад", callback_data="freshman_home"))
    else:
        builder.row(InlineKeyboardButton(
            text="🔙 До списку днів", callback_data="event_schedule"))
    return builder.as_markup()
