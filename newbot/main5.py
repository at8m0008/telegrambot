import asyncio
import os
from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import Message, KeyboardButton
from aiogram.types import ReplyKeyboardRemove
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import CallbackQuery
from aiogram.types import BotCommand
bot = Bot(token='8769594684:AAEL3rj9JB-7AVcirAlqqpcbr8TGf6fHPM4')
dp = Dispatcher()
router = Router()

async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Запустить бота"),
        BotCommand(command="help", description="Что я умею"),
        BotCommand(command="homework", description="Список домашки на сегодня"),
        BotCommand(command="remide", description="Поставить напоминание"),
    ]
    await bot.set_my_commands(commands)
@dp.message(F.text)
async def text(message: Message):
    await message.answer(message.text)
async def main():
    dp.startup.register(set_commands)
    print("бот запущен")
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())