import asyncio
import os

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


bot = Bot(token='8769594684:AAEL3rj9JB-7AVcirAlqqpcbr8TGf6fHPM4')
dp = Dispatcher()
router = Router()

likes = 0
@dp.message(Command('mem'))
async def show_mem(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"👍 {likes}", callback_data="like")]
    ])
    await message.answer('Смешной мем', reply_markup=kb)
@dp.callback_query(F.data == "like")
async def add_like(callback: CallbackQuery):
    global likes
    likes += 1
    new_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"👍 {likes}", callback_data="like")]
    ])
    await callback.message.edit_reply_markup(reply_markup=new_kb)
    await callback.answer()

# votes = {"cafe": 0, "cinema": 0, "home": 0}
# def build_card():
#     text = (
#         "🍿 Куда пойдём после уроков?\n\n"
#         f"Кафе — {votes['cafe']}\n"
#         f"Кино — {votes['cinema']}\n"
#         f"Домой — {votes['home']}"
#     )
#     kb = InlineKeyboardMarkup(inline_keyboard=[[
#         InlineKeyboardButton(text="🍔 Кафе", callback_data="vote_cafe"),
#         InlineKeyboardButton(text="🎬 Кино", callback_data="vote_cinema"),
#         InlineKeyboardButton(text="🏠 Домой", callback_data="vote_home"),
#     ]])
#     return text, kb
# @dp.message(Command("vote"))
# async def open_vote(message: Message):
#     text, kb = build_card()
#     await message.answer(text, reply_markup=kb)
# @dp.callback_query(F.data.startswith("vote_"))
# async def add_vote(callback: CallbackQuery):
#     option = callback.data.removeprefix("vote_")
#     votes[option] += 1
#     text, kb = build_card()
#     await callback.message.edit_text(text, reply_markup=kb)
#     await callback.answer("Голос учтен!")

# @dp.message(CommandStart())
# async def start(message: Message):
#     builder = InlineKeyboardBuilder()
#     builder.button(text = "Домашка", callback_data="homework")
#     builder.button(text="Записаться", callback_data="join")
#     await message.answer("Привет", reply_markup = builder.as_markup())
#
# @dp.callback_query(F.data == "homework")
# async def homework(callback: CallbackQuery):
#     await callback.message.edit_text(
#         "📚 Домашка на завтра:\n\n"
#         "• Математика — № 45\n"
#         "• История — параграф 7"
#     )
#     await callback.answer()

@dp.callback_query(F.data == "join")
async def join_tournament(callback: CallbackQuery):
    new_kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="❌ Отменить запись", callback_data="leave")]
    ])
    await callback.message.edit_text("✅ Ты в списке на турнир! Ждём тебя в субботу.",
        reply_markup=new_kb
    )
    await callback.answer("Записал!")
#
# @dp.callback_query(F.data == "leave")
# async def leave(callback: CallbackQuery):
#     builder = InlineKeyboardBuilder()
#     builder.button(text = "Домашка", callback_data="homework")
#     builder.button(text="Записаться", callback_data="join")
#     await callback.message.edit_text("Ты отменил запись", reply_markup = builder.as_markup())
#     await callback.message.delete()
#     await callback.answer("Закрыл меню")
#
# @dp.callback_query(Command("close"))
# async def close_menu(callback: CallbackQuery):
#     await callback.message.delete()
#     await callback.answer("Закрыл меню")
async def main():
    dp.include_router(router)
    print("бот запущен")
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())