import asyncio
import random
from datetime import datetime
asyncio.set_event_loop(asyncio.new_event_loop())
from pyrogram import Client, filters
import config
import json
import keyboards
import os
bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name='bot'
)
# @bot.on_message()
# async def echo(bot, message):
#     if message.text.lower() == 'привет':
#         await message.reply('Привет')
#     elif message.text.lower() == 'пока':
#         await message.reply('Пока')
#     else:
#         await message.reply(f'ты написал: {message.text}')
# @bot.on_message()
# async def test(bot, message):
#     await message.reply('Это тест')
def button_fillter(button):
    async def func(_, __, msg):
        return msg.text == button.text
    return filters.create(func, 'ButtonFillter', button=button)
@bot.on_message(filters.command('start'))
async def start (bot, message):
    await message.reply('Добро пожаловать!', reply_markup=keyboards.kb_main)
    if not os.path.exists("users.json"):
        with open("users.json", "w") as file:
            json.dump({}, file)

        # читаем файл
    with open("users.json", "r") as file:
        users = json.load(file)

        # добавляем пользователя
    if str(message.from_user.id) not in users:
        users[str(message.from_user.id)] = 100

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)
@bot.on_message(filters.command('photo'))
async def photo (bot, message):
    await bot.send_photo(message.chat.id,'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQS9h4zxHYUJbMaRIyU_mZrwfEeBaGHuV-Cyw&s')
@bot.on_message(filters.command ('gif'))
async def gif (bot, message):
    await bot.send_animation(message.chat.id,'https://i.pinimg.com/originals/e9/7c/bb/e97cbbd9e9db1f44e679c4778b4f4bb7.gif')
@bot.on_message(filters.command ('sticker'))
async def sticker (bot, message):
    await bot.send_sticker(message.chat.id,'CAACAgIAAxkBAAEQikRplI8Y_WNLNHrdbZQ2Yz5g9rGGOQACsWYAAlH74Eqbgd-vSKrpNToE')
@bot.on_message(filters.command ('text'))
async def message (bot, message):
    await bot.send_message(message.chat.id,'согласен')
@bot.on_message(filters.command ('time') | button_fillter(keyboards.btn_time))
async def message (bot, message):
    await bot.send_message(message.chat.id, datetime.now())
@bot.on_message(filters.command ('info') | button_fillter(keyboards.btn_info))
async def info(bot, message):
    await message.reply('Привет! Тут описание что может бот и список команд')
@bot.on_message(filters.command('games') | button_fillter(keyboards.btn_games))
async def games(bot, message):
    await message.reply('Выбери игру', reply_markup=keyboards.kb_games)
@bot.on_message(filters.command('back') | button_fillter(keyboards.btn_back))
async def back(bot, message):
    await message.reply('Возврат в главное меню', reply_markup=keyboards.kb_main)
@bot.on_message(filters.command('rps') | button_fillter(keyboards.btn_rps))
async def rps(bot, message):
    with open('users.json', 'r') as file:
        users = json.load(file)
    if users[str(message.from_user.id)] >= 10:
        await message.reply('Выбери предмет', reply_markup=keyboards.kb_rps)
    else:
        await message.reply(f'Не хватает средств {users[str(message.from_user.id)]} \n Минимальная сумма для игры - 10')
@bot.on_message(button_fillter(keyboards.btn_rock) | button_fillter(keyboards.btn_scissors) | button_fillter(keyboards.btn_paper))
async def choice_rps(bot, message):
    with open('users.json', 'r') as file:
        users = json.load(file)
    rock = keyboards.btn_rock.text
    scissors = keyboards.btn_scissors.text
    paper = keyboards.btn_paper.text
    user = message.text
    pc = random.choice([rock, scissors, paper])
    if user == pc:
        await message.reply('Ничья')
    elif ((user == rock and pc == scissors) or (user == scissors and pc == paper) or (user == paper and pc == rock)):
        await message.reply(f'Ты выиграл. Бот выбрал {pc}', reply_markup=keyboards.kb_games)
        users[str(message.from_user.id)] += 10
    else:
        await message.reply(f'Ты проиграл. Бот выбрал {pc}', reply_markup=keyboards.kb_games)
        users[str(message.from_user.id)] -= 10
    with open('users.json', 'w') as file:
         json.dump(users, file)
@bot.on_message(filters.command('quest') | button_fillter(keyboards.btn_quest))
async def kvest(bot, message):
    await message.reply('Хотите ли вы отправиться в увлекательное путешествие, полное приключений и загадок?', reply_markup=keyboards.inline_kb_start_quest)
@bot.on_callback_query()
async def handle_query(bot, query):
    if query.data == 'start_quest':
        await bot.answer_callback_query(query.id, text='Добро пожаловать в квест под названием Поиски затерянного сокровища',
        show_alert=True)
        await query.message.delete()
        await query.message.reply_text('Ты стоишь перед двумя дверьми, какую выберешь?',
                                       reply_markup=keyboards.inline_kb_door)
    elif query.data == 'l_door':
        await query.message.reply_text('Ты входишь в комнату и видишь злого дракона! Перед тобой два варианта действия:',
                                       reply_markup=keyboards.inline_kb_l_door)
    elif query.data == 'r_door':
        await query.message.reply_text('Ты входишь в комнату, наполненную сокровищами! Тебе можно выбрать только одно из них:',
                                       reply_markup=keyboards.inline_kb_r_door)
    elif query.data == 'stop':
        await query.message.reply_text('Ты решил остаться на месте. Может передумаешь?:',  reply_markup=keyboards.inline_kb_stop)
    elif query.data == 'dragon':
        await bot.answer_callback_query(query.id, text='Ты сражаешься с драконом, но он оказывается слишком сильным, ты погибаешь',
                                        show_alert=True)
    elif query.data == 'run':
        await bot.answer_callback_query(query.id, text='Ты пытаешься убежать, но дракон догоняет тебя и съедает',
                                        show_alert=True)
    elif query.data == 'corona':
        await bot.answer_callback_query(query.id, text='Ты берешь золотою корону и выходишь из комнаты. Поздравляю, ты победил',
                                        show_alert=True)
    elif query.data == 'kinzhal':
        await bot.answer_callback_query(query.id, text='Ты берешь серебрянный кинжал и выходишь из комнаты. К сожалению, он ничего не стоит.', show_alert=True)
    elif query.data == 'book':
        await bot.answer_callback_query(query.id, text='Ты берешь старую книгу и выходишь из комнаты. Книга оказывается магической! Ты открываешь страницу и исчезаешь.', show_alert=True)
    elif query.data == 'sstop':
        await bot.answer_callback_query(query.id, text='Потолок провалился. Игра окончена(',
                                        show_alert=True)
bot.run()