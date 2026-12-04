import asyncio
import os
from multiprocessing.connection import answer_challenge

from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.filters import CommandStart
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import Message, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.types import ReplyKeyboardRemove
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import CallbackQuery
from aiogram.types import BotCommand

from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter

bot = Bot(token='8769594684:AAEL3rj9JB-7AVcirAlqqpcbr8TGf6fHPM4')
dp = Dispatcher(storage=MemoryStorage())
router = Router()

class Form(StatesGroup):
    name = State()
    lvl = State()
    place = State()
@router.message(Command('anketa'))
async def show_form(message: Message, state: FSMContext):
    await state.set_state(Form.name)
    await message.answer("Привет! Давай заполним анкету. Какой твой ник?")

@dp.message(Form.name)
async def process_name(message: Message, state: FSMContext):
    text = message.text
    if text is None:
        await message.answer("Мне нужно имя текстом, а не картинкой 🙂")
        return
    name = text.strip()
    if not name:
        await message.answer("Кажется, ты прислал пустое сообщение. Как тебя зовут?")
        return
    if len(name) > 30:
        await message.answer("Ого, какое длинное! Давай покороче, до 30 символов.")
        return
    await state.update_data(name=name)
    await message.answer(f"Приятно познакомиться, {name}! Какой у тебя уровень?")
    await state.set_state(Form.lvl)

@dp.message(Form.lvl)
async def lvl(message: Message, state: FSMContext):
    text = message.text
    if text is None or not text.isdigit():
        await message.answer("Нужно число")
        return
    age = int(text)
    await state.update_data(age=age)
    await message.answer(f"Отлично, записал! У тебя {age} уровень. Какой твой любимый режим?")
    await state.set_state(Form.place)
@dp.message(Form.place)
async def place(message: Message, state: FSMContext):
    text = message.text
    if text == "Pvp" or text == "PvE" or text == "Рейды":
        await message.answer(f"Записал. твой любимый режим - {text}")
        await state.clear()
    else:
        await message.answer("Выбери из списка: PvP, PvE, Рейды")
# @dp.message(Form.age)
# async def process_age(message: Message, state: FSMContext):
#     text = message.text
#     if text is None or not text.isdigit():
#         await message.answer("Хм, мне нужно число, например 14. Попробуй ещё раз 🙂")
#         return
#     age = int(text)
#     await state.update_data(age=age)
#     await state.set_state(Form.minutes)
#     await message.answer(f"Отлично, записал! Тебе {age} лет.")
#     await state.clear()

# @dp.message(Form.minutes)
# async def process_minutes(message: Message, state: FSMContext):
#     try:
#         minutes = int(message.text)
#     except (ValueError, TypeError):
#         await message.answer("Это не похоже на число минут. Напиши, например, 30 ⏰")
#         return
#     if minutes <= 0:
#         await message.answer("Минут должно быть больше нуля 🙂")
#         return
#     await state.update_data(minutes=minutes)
#     await message.answer(f"Окей, напомню через {minutes} минут!")
#     await state.clear()
#



async def main():
    dp.include_router(router)
    print("бот запущен")
    await dp.start_polling(bot, allowed_updates=["message", "callback_query"])
if __name__ == "__main__":
    asyncio.run(main())