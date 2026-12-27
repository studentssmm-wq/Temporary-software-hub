from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.features.users.user_repository import find_user_by_id
from app.shared.main_keyboard import main_menu
from app.shared.screens import show_screen

menu_router = Router()


@menu_router.message(Command("menu"))
async def menu_command_handler(message: Message, session: AsyncSession, state: FSMContext):
    await state.clear()
    if message.from_user is None:
        return

    user = await find_user_by_id(session, message.from_user.id)
    text, keyboard = main_menu(user, message.from_user.id)
    await message.answer(text, reply_markup=keyboard)


# back_to_main лишається для кнопок у старих повідомленнях адмін-панелі.
@menu_router.callback_query(F.data.in_({"main_menu", "back_to_main"}))
async def main_menu_callback_handler(callback: CallbackQuery, session: AsyncSession, state: FSMContext):
    await state.clear()
    user = await find_user_by_id(session, callback.from_user.id)
    text, keyboard = main_menu(user, callback.from_user.id)
    await show_screen(callback, text, keyboard)
    await callback.answer()
