from html import escape

from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from sqlalchemy.ext.asyncio import AsyncSession
from app.features.users.user_repository import find_user_by_id
from app.features.payments.payment_service import generate_payment_link
from aiogram.types import ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from app.features.users.registration_states import Registration
from app.shared.main_keyboard import home_button
from app.shared.screens import show_screen

profile_router = Router()




def get_profile_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎫 Мої замовлення", callback_data="ticket:orders")],
        [InlineKeyboardButton(text="✏️ Змінити свої дані", callback_data="profile_edit")],
        [home_button()]
    ])


def get_profile_edit_kb() -> InlineKeyboardMarkup:
    """Зміна одного поля (з бота квитків) або повне заповнення заново."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✏️ Прізвище", callback_data="ticket:prof_edit_last_name"),
         InlineKeyboardButton(text="✏️ Ім'я", callback_data="ticket:prof_edit_first_name")],
        [InlineKeyboardButton(text="✏️ Інститут / Статус", callback_data="ticket:prof_edit_institute")],
        [InlineKeyboardButton(text="✏️ Групу / Примітку", callback_data="ticket:prof_edit_group")],
        [InlineKeyboardButton(text="🔄 Заповнити все заново", callback_data="edit_profile")],
        [InlineKeyboardButton(text="🔙 Назад", callback_data="main_profile")]
    ])


def profile_text(user) -> str:
    full_name = f"{user.last_name or ''} {user.first_name}".strip()

    # «Я не студент» записує редагування одного поля, реєстрація лишає institute порожнім.
    if user.institute and user.institute != "Я не студент":
        status_info = f"🏢 <b>Інститут:</b> {escape(user.institute)}"
        if user.student_group:
            status_info += f"\n📚 <b>Група:</b> {escape(user.student_group)}"
    else:
        status = user.non_student_type or user.student_group or "Гість"
        status_info = f"💼 <b>Статус:</b> {escape(status)}"

    system_role = "Адміністратор" if user.user_role == "admin" else "Користувач"

    return (
        f"👤 <b>Ваш профіль</b>\n"
        f"──────────────\n"
        f"📝 <b>Ім'я:</b> {escape(full_name)}\n"
        f"{status_info}\n"
        f"🎂 <b>Дата народження:</b> {user.birth_date.strftime('%d.%m.%Y')}\n"
        f"🚻 <b>Стать:</b> {escape(user.gender)}\n"
        f"──────────────\n"
        f"🛡 <b>Роль:</b> {system_role}\n"
    )


@profile_router.callback_query(F.data == "main_profile")
async def show_profile_handler(callback: CallbackQuery, session: AsyncSession, state: FSMContext):
    await state.clear()
    user = await find_user_by_id(session, callback.from_user.id)
    if not user:
        await callback.message.answer("Будь ласка, зареєструйтесь через /register")
        await callback.answer()
        return

    await show_screen(callback, profile_text(user), get_profile_kb(), parse_mode="HTML")
    await callback.answer()


@profile_router.callback_query(F.data == "profile_edit")
async def choose_field_handler(callback: CallbackQuery, session: AsyncSession):
    if not await find_user_by_id(session, callback.from_user.id):
        return await callback.answer("Спочатку зареєструйтеся", show_alert=True)
    await callback.message.edit_reply_markup(reply_markup=get_profile_edit_kb())
    await callback.answer()


@profile_router.callback_query(F.data == "edit_profile")
async def edit_profile_handler(callback: CallbackQuery, state: FSMContext, session: AsyncSession):
    """Запускає FSM реєстрації по новій для оновлення даних"""

    user = await find_user_by_id(session, callback.from_user.id)
    if not user:
        return await callback.answer("Спочатку зареєструйтеся", show_alert=True)
    await state.clear()
    await state.update_data(phone_number=user.phone_number)

    await state.update_data(
        telegram_id=callback.from_user.id,
        telegram_tag=callback.from_user.username
    )


    await callback.message.delete()


    await callback.message.answer(
        "🔄 <b>Оновлення даних</b>\n\nБудь ласка, введіть свій актуальний ПІБ (Прізвище та Ім'я):",
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove()
    )


    await state.set_state(Registration.full_name)
    await callback.answer()


@profile_router.callback_query(F.data == "topup_balance")
async def topup_balance_handler(callback: CallbackQuery, session: AsyncSession):
    from app.core.config import ENABLE_PAYMENTS
    if not ENABLE_PAYMENTS:
        return await callback.answer("Оплати вимкнено в тестовому середовищі", show_alert=True)

    unique_comment, payment_link = await generate_payment_link(session, callback.from_user.id)


    pay_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="💳 Оплатити через Monobank", url=payment_link)],
        [InlineKeyboardButton(text="🔙 Назад до профілю",
                              callback_data="main_profile")]
    ])

    text = (
        "💳 <b>Поповнення балансу</b>\n\n"
        "Натисніть кнопку нижче, щоб безпечно перейти до оплати через Монобанк.\n\n"
        "💡 <i>Ви можете ввести будь-яку суму. 1 грн = 1 🦝 Єнот-токен.</i>\n\n"
        "⚠️ <b>Важливо:</b> Не змінюйте коментар до платежу, інакше система не зможе автоматично нарахувати вам токени!"
    )

    await callback.message.edit_text(text=text, parse_mode="HTML", reply_markup=pay_kb)
    await callback.answer()
