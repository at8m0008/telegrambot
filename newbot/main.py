import asyncio
import os
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
router = Router()
@router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я <b>Цыплёнок-помощник</b> 🐤 "
        "Напиши /help, чтобы узнать, что я умею."
    )
@router.message(Command("help"))
async def cmd_start(message: Message):
    await message.answer("Я понимаю команды /start и /help, "
        "а ещё умею здороваться. Напиши мне «привет»!")
@router.message(F.text.lower().contains("привет"))
async def hello(message: Message):
    await message.answer("И тебе привет! 👋")
@router.message(Command("about"))
async def cmd_start(message: Message):
    await message.answer(
        "Я учебный бот, меня пишет такой-то на aiogram"
    )
@router.message(F.text.lower().contains("спасибо"))
async def thank(message: Message):
    await message.answer("Всегда пожалуйста! 🐤")
@router.message(F.text == "меню")
async def menu(message: Message):
    await message.answer("/start, /help, /about, привет, спасибо, меню, /link")

@router.message(Command("link"))
async def link_handler(message: Message):
    await message.answer(
        "Открой свой <a href=\"https://google.com\">браузер</a>", parse_mode="HTML"
    )

async def main():
    bot = Bot(token = '8769594684:AAEL3rj9JB-7AVcirAlqqpcbr8TGf6fHPM4')
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())

