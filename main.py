import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.fsm.storage.memory import MemoryStorage


from config import BOT_TOKEN
from src.handlers import router
# from db.database import init_db

bot =Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())           #обработчик входящих обновлений



async def main():
    # init_db()
    dp.include_router(router=router)
    await dp.start_polling(bot)


if __name__== '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
