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

class Join(StatesGroup):
    nick = State()
    game = State()
    rank = State()

@dp.message(Command("cancel"), StateFilter("*"))
async def cancel_dialog(message: Message, state: FSMContext):
    current = await state.get_state()
    if current is None:
        await message.answer("Сейчас нечего отменять 🐤")
        return
    await state.clear()
    await message.answer("Окей, отменил анкету 🐤 Если что — набери /join, чтобы начать заново."
    )

@router.message(Command('anketa'))
async def show_form(message: Message, state: FSMContext):
    await state.set_state(Join.nick)
    await message.answer("Привет! Давай заполним анкету. Какой твой ник?")




async def main():
    dp.include_router(router)
    print("бот запущен")
    await dp.start_polling(bot, allowed_updates=["message", "callback_query"])
if __name__ == "__main__":
    asyncio.run(main())