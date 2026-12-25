import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, Router
from .registration import register_registration_handlers
from .catalog import register_catalog_handlers
from .cart import register_cart_handlers

def build_router() -> Router:
    router = Router()
    register_registration_handlers(router)
    register_catalog_handlers(router)
    register_cart_handlers(router)
    return router

async def main() -> None:
    load_dotenv()
    token = os.getenv("BOT_TOKEN")
    dispatcher = Dispatcher()
    dispatcher.include_router(build_router())
    async with Bot(token=token) as bot:
        await dispatcher.start_polling(bot)

if __name__ == '__main__':
     asyncio.run(main())