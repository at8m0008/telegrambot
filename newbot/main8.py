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

# class Form(StatesGroup):
#     name = State()
#     age = State()
#     subject = State()
#
# @router.message(Command('anketa'))
# async def show_form(message: Message, state: FSMContext):
#     await state.set_state(Form.name)
#     await message.answer("Привет! Давай заполним анкету. Какой твой ник?")
#
# @router.message(Form.name)
# async def got_nick(message: Message, state: FSMContext):
#     await state.update_data(
#         name=message.text, name_lenght=len(message.text),)
#     await state.set_state(Form.age)
#     await message.answer(f"Отлично, {message.text}! Сколько тебе лет?")
#
# @router.message(Form.age)
# async def got_age(message: Message, state: FSMContext):
#     await state.update_data(age=message.text)
#     await state.set_state(Form.subject)
#     await message.answer("Записал! Любимый предмет?")
#
# @router.message(Form.subject)
# async def got_subject(message: Message, state: FSMContext):
#     await state.update_data(subject=message.text)
#     data = await state.get_data()
#     name = data["name"]
#     age = data["age"]
#     subject = data["subject"]
#
#     await message.answer(
#         "🐤 Готово! Вот твоя анкета:\n"
#         f"Имя: {name}\n"
#         f"Возраст: {age}\n"
#         f"Любимый предмет: {subject}"
#     )
#     await state.clear()

class Gg(StatesGroup):
    nick = State()
    game = State()
    hours = State()

@router.message(Command('zayavka'))
async def show_form(message: Message, state: FSMContext):
    await state.set_state(Gg.nick)
    await message.answer('Привет. заполним заявку. Напиши свой ник')
@router.message(Gg.nick)
async def got_nick(message: Message, state: FSMContext):
    await state.update_data(nick=message.text)
    await state.set_state(Gg.game)
    await message.answer('Какая любимая игра')
@router.message(Gg.game)
async def got_game(message: Message, state: FSMContext):
    await state.update_data(game=message.text)
    await state.set_state(Gg.hours)
    await message.answer('Cколько часов играешь')

@router.message(Gg.hours)
async def got_hours(message: Message, state: FSMContext):
    await state.update_data(hours=message.text)
    await state.set_state(Gg.hours)
    data = await state.get_data()
    if not message.text.isdigit():
        await message.answer('Это не похоже на число')
        return 
    await message.answer( "🐤 Готово! Вот твоя заявка:\n"
        f"Ник: {data['nick']}\n"
        f"Игра: {data['game']}\n"
        f"Время в неделю: {data['hours']}"
    )
    await state.clear()

async def main():
    dp.include_router(router)
    print("бот запущен")
    await dp.start_polling(bot, allowed_updates=["message", "callback_query"])
if __name__ == "__main__":
    asyncio.run(main())