"""Перехід між екранами меню без нових повідомлень у чаті."""
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message


async def show_screen(callback: CallbackQuery, text: str, keyboard: InlineKeyboardMarkup, **kwargs) -> None:
    """Замінює текстове повідомлення з меню; під фото, відео чи недоступним повідомленням надсилає нове."""
    message = callback.message
    if isinstance(message, Message) and message.text is not None:
        try:
            await message.edit_text(text, reply_markup=keyboard, **kwargs)
            return
        except TelegramBadRequest as error:
            if "message is not modified" in error.message:
                return
    chat_id = message.chat.id if message else callback.from_user.id
    await callback.bot.send_message(chat_id, text, reply_markup=keyboard, **kwargs)
