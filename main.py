import asyncio

from config.bot_config import bot, dp
from config.routers import connect_router


if __name__ == "__main__":
    connect_router()
    asyncio.run(dp.start_polling(bot))
