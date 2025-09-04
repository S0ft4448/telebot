from config.bot_config import dp
from app.main_handler import router as main_roter


def connect_router():
    dp.include_router(main_roter)