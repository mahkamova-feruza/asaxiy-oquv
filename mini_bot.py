

import asyncio
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message
import os
from dotenv import load_dotenv
load_dotenv()
BOT_TOKEN=os.getenv("BOT_TOKEN")

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer("Asaxiy o'quv do'koniga xush kelibsiz!")

async def main():
    dispatcher = Dispatcher()
    dispatcher.include_router(router)
    async with Bot(token=BOT_TOKEN) as bot:
        await dispatcher.start_polling(bot)
asyncio.run(main())

