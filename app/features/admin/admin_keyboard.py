from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


ADMIN_PANEL_TEXT = "👋 Вітаю в панелі адміністратора!\n\nОберіть потрібну дію з меню нижче:"


def get_back_to_admin_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Адмін-панель", callback_data="main_admin")]])


def get_admin_main_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="🎟 Квитки та події", callback_data="ticket:admin_home")
    builder.button(text="❓ FAQ та підтримка", callback_data="support:admin")

    builder.row(InlineKeyboardButton(
        text="📊 Статистика", callback_data="admin_stats"))
    builder.row(
        InlineKeyboardButton(text="👑 Призначити адміна",
                             callback_data="admin_assign_admin"),
        InlineKeyboardButton(text="🤝 Призначити волонтера",
                             callback_data="admin_assign_volunteer")
    )
    builder.row(InlineKeyboardButton(
        text="📢 Розсилка", callback_data="admin_broadcast"))

    builder.row(InlineKeyboardButton(
        text="🏠 Головне меню", callback_data="main_menu"))
    return builder.as_markup()


def get_schedule_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text="➕ Додати розклад", callback_data="schedule_add"))
    builder.row(InlineKeyboardButton(
        text="🗑 Видалити розклад", callback_data="schedule_delete"))
    builder.row(InlineKeyboardButton(
        text="🔙 Назад", callback_data="main_admin"))
    return builder.as_markup()


def get_finish_upload_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(InlineKeyboardButton(
        text="✅ Завершити завантаження", callback_data="schedule_finish"))
    return builder.as_markup()


def get_days_for_delete_kb(days: list[int]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for d in days:

        builder.button(text=f"{d} число", callback_data=f"del_sched_{d}")

    builder.adjust(3)
    builder.row(InlineKeyboardButton(text="🔙 Скасувати",
                callback_data="admin_schedule_menu"))
    return builder.as_markup()


def get_broadcast_target_kb() -> InlineKeyboardMarkup:
    """Клавіатура для вибору аудиторії розсилки"""
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(
            text="📍 Тільки тим, хто на території", callback_data="broadcast_on")
    )
    builder.row(
        InlineKeyboardButton(
            text="❌ Тільки тим, хто поза територією", callback_data="broadcast_off")
    )
    builder.row(
        InlineKeyboardButton(text="🌐 Абсолютно всім",
                             callback_data="broadcast_all")
    )
    builder.row(
        InlineKeyboardButton(text="🔙 Скасувати", callback_data="admin_cancel")
    )

    return builder.as_markup()


def get_broadcast_type_kb() -> InlineKeyboardMarkup:
    """Клавіатура для вибору коли робити розсилку"""
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(text="⚡️ Зараз", callback_data="bcast_type_now"),
        InlineKeyboardButton(text="🕒 На конкретний час",
                             callback_data="bcast_type_scheduled")
    )
    builder.row(InlineKeyboardButton(
        text="🗑 Керування запланованими", callback_data="scheduled_list"))
    builder.row(
        InlineKeyboardButton(text="🔙 Скасувати", callback_data="admin_cancel")
    )

    return builder.as_markup()


def get_broadcast_date_kb() -> InlineKeyboardMarkup:
    """Клавіатура для вибору дати розсилки (Тиждень першокурсника)"""
    builder = InlineKeyboardBuilder()



    builder.row(
        InlineKeyboardButton(
            text="1 вересня", callback_data="bcast_date_01.09"),
        InlineKeyboardButton(
            text="2 вересня", callback_data="bcast_date_02.09")
    )
    builder.row(
        InlineKeyboardButton(
            text="3 вересня", callback_data="bcast_date_03.09"),
        InlineKeyboardButton(
            text="4 вересня", callback_data="bcast_date_04.09")
    )
    builder.row(
        InlineKeyboardButton(text="🔙 Скасувати", callback_data="admin_cancel")
    )

    return builder.as_markup()
