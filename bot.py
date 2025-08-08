import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from handlers import commands
from ai import CV
import asyncio


load_dotenv()

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(commands.router)
dp.include_router(CV.router)


async def main():
    await dp.start_polling(bot)


if __name__=='__main__':
    asyncio.run(main())