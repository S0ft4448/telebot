from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from config.bot_config import bot, dp

router = Router()

@router.message(Command("start"))
async def start(mess: Message):
    await mess.answer("Bot stardet!")
    