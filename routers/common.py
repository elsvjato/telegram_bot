from aiogram import Router, types
from aiogram.enums import ChatAction

router = Router(name=__name__)


@router.message()
async def error_message(message: types.Message):
    await message.bot.send_chat_action(
        chat_id=message.chat.id,
        action=ChatAction.TYPING,
    )
    await message.answer(
        text="Something went wrong🤕. Try again: /start",
        parse_mode=None,
    )