from pathlib import Path

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from config.bot_config import bot, dp

router = Router()

photo_path = Path("photo")

def check_path(path: Path):
    if not path.exists():
        photo_path.mkdir(parents=True)

@router.message(Command("start"))
async def start(mess: Message):
    await mess.answer("Bot stardet!")
    await bot.send_sticker(mess.from_user.id, "CAACAgIAAxkBAAEBkOJoux95ltMEoEHfjKLATdnZAdt52QACCmkAAogQSUsvYGALWuc5SzYE")

@router.message(F.photo)
async def photo_handler(mess: Message):
    await bot.send_message(
        mess.from_user.id,
        "Your mess it's photo"
    )
    await bot.send_message(
        mess.from_user.id,
        str(mess.photo[-1]))
    

    file = await bot.get_file(mess.photo[-1].file_id)
    check_path(photo_path)
    await bot.download_file(
        file.file_path,
        photo_path/ f"photo_{file.file_unique_id}.jpg"
        )
    