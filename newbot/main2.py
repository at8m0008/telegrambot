import asyncio
import os
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.types import FSInputFile

bot = Bot(token='8769594684:AAEL3rj9JB-7AVcirAlqqpcbr8TGf6fHPM4')
dp = Dispatcher()
SAVED_PHOTO = "AgACAgIAAxkDAANwavM2HgmftmNtmvlcEn3cG2p9pWkAAu4faxsuI5hLtHtqtaIaleoBAAMCAAN4AAM9BA"
# @dp.message(F.text)
# async def reverse_handler(message: Message):
#     reversed_text = message.text[::-1]
# #     await message.answer(reversed_text)
# text ="Бот считает мои слова"
# words = text.split()
# print(words)
# print(len(words))

# @dp.message(F.text == "/cat")
# async def send_cat(message: Message):
#     url = "https://cataas.com/cat"
#     await message.answer_photo(photo=url, caption="Держи котика🐱")

@dp.message(F.text == "/meme")
async def send_meme(message: Message):
    photo = FSInputFile("planet.png")
    await message.answer_photo(photo=photo, caption="Мем дня 🐤")

@dp.message(F.text == "/logo")
async def send_logo(message: Message):
    await message.answer_photo(photo=SAVED_PHOTO, caption="Наш логотип 🐤")

@dp.message(F.text)
async def transform_handler(message: Message):
    text = message.text
    loud = text.upper()
    reversed_text = text[:: -1]
    count = len(text.split())
    strip = text.strip().title()

    answer = (
        f"Капсом: {loud}\n"
        f"Наоборот: {reversed_text}\n"
        f"Слов: {count}\n"
        f"Без пробелов: {strip}\n"
        f"Символов: {len(message.text)}"
    )
    await message.answer(answer)

@dp.message(F.document)
async def document(message: Message):
    doc = message.document
    size_kb = doc.file_size/1024
    await message.answer(f"Принял документ! {doc.file_name}\n Размер {size_kb}")

@dp.message(F.voice)
async def voice(message: Message):
    await message.answer(f"Голосовые я пока не расшифровываю, но {message.voice.duration} секунд послушал!")

@dp.message(F.sticker)
async def sticker(message: Message):
    sticker_id = message.sticker.file_id
    await message.answer_sticker(sticker = sticker_id)

@dp.message(F.photo)
async def grab_id(message: Message):
    await message.answer(f"Сохранил твоё фото!{message.photo[-1].file_id}")

async def main():
    print("бот запущен")
    # @dp.message(F.text)
    # async def shout_handler(message: Message):
    #     loud = message.text.upper()
    #     await message.answer(loud)
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())

