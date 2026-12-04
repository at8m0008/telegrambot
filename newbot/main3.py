import asyncio
import os
from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import Message, KeyboardButton
from aiogram.types import ReplyKeyboardRemove


bot = Bot(token='8769594684:AAEL3rj9JB-7AVcirAlqqpcbr8TGf6fHPM4')
dp = Dispatcher()

@dp.message(Command("bot"))
async def bot_handler(message: Message):
    builder2 = ReplyKeyboardBuilder()
    builder2.add(KeyboardButton(text="🎮 Компьютерный клуб"))
    builder2.add(KeyboardButton(text="🍕 Пиццерия"))
    builder2.add(KeyboardButton(text="🏀 Площадка"))
    builder2.add(KeyboardButton(text="🏠 Остаться дома"))
    builder2.adjust(2, 2)
    await message.answer("Куда сегодня?",
        reply_markup=builder2.as_markup(resize_keyboard=True),)

@dp.message(F.text == "🎮 Компьютерный клуб")
async def pc(message: Message):
    await message.answer("Отличный выбор!")

@dp.message(F.text =="🍕 Пиццерия" )
async def pizza(message: Message):
    await message.answer("Отличный выбор, беру двойной сыр!")

@dp.message(F.text =="🏀 Площадка" )
async def basc(message: Message):
    await message.answer("Отличный выбор!")

@dp.message(F.text == "🏠 Остаться дома")
async def clear(message: Message):
    await message.answer("Тоже вариант, врубаем сериал 🍿", reply_markup=ReplyKeyboardRemove(),)

@dp.message(CommandStart())
async def start_handler(message: Message):
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="📚 Добавить домашку"))
    builder.add(KeyboardButton(text="📋 Мой список"))
    builder.add(KeyboardButton(text="🗑 Очистить всё"))
    builder.adjust(2, 1)
    await message.answer(
        "Привет! Я Цыплёнок-помощник 🐥 Выбери, что сделать:",
        reply_markup=builder.as_markup(resize_keyboard=True),
    )

@dp.message(F.text == "📋 Мой список")
async def show_list(message: Message):
    await message.answer("Пока твой список домашки пуст 📭")

@dp.message(F.text =="📚 Добавить домашку" )
async def add_homework(message: Message):
    await message.answer("Окей! Напиши, что задали — я запомню ✍️")

@dp.message(F.text == "🗑 Очистить всё")
async def clear_all(message: Message):
    await message.answer("Готово, список чистый 🧹", reply_markup=ReplyKeyboardRemove(),)



async def main():
    print("бот запущен")
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())