from aiogram import Dispatcher, Router, Bot, F
from aiogram.filters import Command
from aiogram.types import Message
import asyncio
import logging

token_month3 = "8173342671:AAEeuORK-T-TZcrBEAsDf1siuEiqITN0xV0"

router_main = Router()

@router_main.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Бот работает:)')

@router_main.message(Command('about'))
async def about_handler(message: Message):
    await message.answer('Все что умеет бот это приветствовать и прощаться (')

@router_main.message(F.text == 'Привет')
async def hello_handler(message: Message):
    await message.answer("Здраствуй ) ")

@router_main.message(F.text == 'Пока')
async def _handler(message: Message):
    await message.answer("До свидание (")



async def main():
    bot = Bot(token=token_month3)
    dp = Dispatcher()
    dp.include_router(router=router_main)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())