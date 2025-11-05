from aiogram import Router, F, types

router = Router(name=__name__)

any_media_filter = F.photo | F.video | F.document


@router.message(F.photo, ~F.caption)
async def handle_photo_no_caption(message: types.Message):
    caption = "I can't see🤕, sorry. Please send me a text message?"
    await message.reply_photo(
        photo=message.photo[-1].file_id,
        caption=caption,
    )

@router.message(any_media_filter, ~F.caption)
async def handle_any_media_no_caption(message: types.Message):
    if message.document or message.video:
        await message.reply("Sorry I can't check what's here is🤕. Please try to write a text😇")
    else:
        await message.reply("Sorry I don't know what it is🤕. Please try to write a text😇")


@router.message(any_media_filter, F.caption)
async def handle_any_media_w_caption(message: types.Message):
    await message.reply(f"I can't read your media🤕, sorry. But I'll try to check your text: \"{message.caption!r}\" 😇")