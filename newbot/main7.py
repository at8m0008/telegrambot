import asyncio
import os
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

class Anketa(StatesGroup):
    name = State()
    age = State()
    nick = State()

@router.message(Command('anketa'))
async def show_anketa(message: Message, state: FSMContext):
    await state.set_state(Anketa.nick)
    await message.answer("Привет! Давай заполним анкету. Какой твой ник?")

@router.message(StateFilter(Anketa.nick))
async def get_nick(message: Message, state: FSMContext):
    await state.update_data(nick=message.text)
    await state.set_state(Anketa.name)
    await message.answer(f"Отлично, {message.text}! Как тебя зовут?")


@router.message(StateFilter(Anketa.name))
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Anketa.age)
    await message.answer(f"Отлично, {message.text}! Сколько тебе лет?")

@router.message(StateFilter(Anketa.age))
async def get_age(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer('Это не похоже на число')
        return
    await state.update_data(age=message.text)
    data = await state.get_data()
    await state.clear()
    await message.answer(f"Готово! {data['nick']}, {data['name']}, {data['age']} лет. Анкета сохранена.")


async def main():
    dp.include_router(router)
    print("бот запущен")
    await dp.start_polling(bot, allowed_updates=["message", "callback_query"])
if __name__ == "__main__":
    asyncio.run(main())