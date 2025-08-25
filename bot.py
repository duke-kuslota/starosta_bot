import asyncio, logging
from aiogram import Bot, Dispatcher
from aiogram.enums.parse_mode import ParseMode
from aiogram.client.default import DefaultBotProperties
from handlers import router
from database import init_db   # ← добавили импорт

BOT_TOKEN = "8215800993:AAEOAixippeLyPE1nnz963Suhy7g5KAgvoo"

async def main():
    await init_db()  # ← обязательно инициализируем БД и студентов

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    asyncio.run(main())