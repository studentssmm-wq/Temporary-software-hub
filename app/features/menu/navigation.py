from aiogram import F, Router
from aiogram.filters import BaseFilter, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message, ReplyKeyboardRemove

from app.core.models import User
from app.shared.main_keyboard import FRESHMAN_MENU_TEXT, get_freshman_menu_kb, home_button, main_menu
from app.shared.screens import show_screen

navigation_router = Router(name="navigation")


REGISTER_TEXT = "Для цього розділу зареєструйтеся."


def register_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📝 Зареєструватися", callback_data="main_register")],
        [home_button()]])


class GuestFilter(BaseFilter):
    async def __call__(self, event, session):
        return not await session.get(User, event.from_user.id)


@navigation_router.message(Command("cancel"))
@navigation_router.message(F.text == "❌ Скасувати")
async def cancel(message: Message, state: FSMContext, session):
    await state.clear()
    await message.answer("Дію скасовано.", reply_markup=ReplyKeyboardRemove())
    text, keyboard = main_menu(await session.get(User, message.from_user.id), message.from_user.id)
    await message.answer(text, reply_markup=keyboard)


# Має стояти перед обробниками тих самих кнопок для зареєстрованих.
@navigation_router.callback_query(F.data.in_({"freshman_home", "ticket:home", "ticket:orders", "main_profile"}),
                                  GuestFilter())
async def guest_registration(callback: CallbackQuery):
    await callback.answer()
    await show_screen(callback, REGISTER_TEXT, register_keyboard())


@navigation_router.message(Command("tickets"), GuestFilter())
async def guest_tickets_command(message: Message):
    await message.answer(REGISTER_TEXT, reply_markup=register_keyboard())


@navigation_router.callback_query(F.data == "freshman_home")
async def freshman(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await show_screen(callback, FRESHMAN_MENU_TEXT, get_freshman_menu_kb())
    await callback.answer()


@navigation_router.message(F.text == "🏠 Головне меню")
async def home_text(message: Message, state: FSMContext, session):
    await state.clear()
    text, keyboard = main_menu(await session.get(User, message.from_user.id), message.from_user.id)
    await message.answer(text, reply_markup=keyboard)
