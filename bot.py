import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from config import load_config
from database.db import DataBase

logging.basicConfig(
    level=logging.WARNING,  # Общий уровень логирования (для всех логгеров)
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

# Устанавливаем уровень логирования для aiogram в INFO (или DEBUG)
logging.getLogger("aiogram").setLevel(logging.INFO)


async def main():
    config = load_config()
    bot = Bot(token=config.tg_bot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    dp["config"] = config
    dp["db"] = DataBase()
    dp["dp"] = dp

    #import StartHandler
    from handlers.start_handlers import router as start_handlers
    dp.include_router(start_handlers)

    #Import AdminHandlers
    from handlers.admin_handlers.admin_utm import router as admin_utm_handlers
    from handlers.admin_handlers.admin_mailing_router import router as admin_mailing_handlers
    from handlers.admin_handlers.admin_handlers import router as admin_handlers
    from handlers.admin_handlers.peoples_handlers import router as peoples_handlers
    from handlers.admin_handlers.admin_card_handlers import router as card_handlers
    from handlers.admin_handlers.admin_logs import router as admin_logs

    dp.include_router(admin_utm_handlers)
    dp.include_router(admin_mailing_handlers)
    dp.include_router(admin_handlers)
    dp.include_router(peoples_handlers)
    dp.include_router(card_handlers)
    dp.include_router(admin_logs)


    #Import UserHandlers

    from handlers.user_handlers.user_handlers import router as user_handlers
    from handlers.user_handlers.about_me_handlers import router as about_me_handlers
    from handlers.user_handlers.gallery_handlers import router as gallery_handlers
    from handlers.user_handlers.sign_up_handlers import router as sign_up_handlers
    from handlers.user_handlers.how_to_get_handlers import router as how_to_get_handlers
    from handlers.user_handlers.cabinet import router as cabinet_handlers
    from handlers.user_handlers.social import router as social_handlers
    from handlers.user_handlers.cooperation_handlers import router as cooperation_handlers
    from handlers.user_handlers.lounge_handlers import router as lounge_handlers
    from handlers.user_handlers.car_handlers import router as car_handlers

    dp.include_router(user_handlers)
    dp.include_router(about_me_handlers)
    dp.include_router(gallery_handlers)
    dp.include_router(sign_up_handlers)
    dp.include_router(how_to_get_handlers)
    dp.include_router(cabinet_handlers)
    dp.include_router(social_handlers)
    dp.include_router(cooperation_handlers)
    dp.include_router(lounge_handlers)
    dp.include_router(car_handlers)

    try:
        await bot.delete_webhook()
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Ошибка при запуске бота: {e}")
        await bot.close()


if __name__ == "__main__":
    asyncio.run(main())
