from pyrogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from pyrogram import emoji
btn_info = KeyboardButton(f'{emoji.INFORMATION} Инфо')
btn_games = KeyboardButton(f'{emoji.VIDEO_GAME} Игры')
btn_profile = KeyboardButton(f'{emoji.PERSON} Профиль')
btn_time = KeyboardButton(f'{emoji.ALARM_CLOCK} Время')


kb_main = ReplyKeyboardMarkup(
    keyboard= [
        [btn_info, btn_games, btn_profile, btn_time]
    ],
    resize_keyboard=True
)
btn_rps = KeyboardButton(f'{emoji.PLAY_BUTTON} Камень ножницы бумага')
btn_quest = KeyboardButton(f'{emoji.CITYSCAPE_AT_DUSK} Квест')
btn_back = btn_profile = KeyboardButton(f'{emoji.BACK_ARROW} назад')

kb_games = ReplyKeyboardMarkup(
    keyboard=[
        [btn_rps],
        [btn_quest, btn_back]
    ],
    resize_keyboard=True
)
btn_rock = KeyboardButton(f'{emoji.ROCK} Камень')
btn_scissors = KeyboardButton(f'{emoji.SCISSORS} Ножницы')
btn_paper =  KeyboardButton(f'{emoji.NOTEBOOK} Бумага')

kb_rps = ReplyKeyboardMarkup(
    keyboard=[
                [btn_rock, btn_paper, btn_scissors],
                [btn_back]
            ],
    resize_keyboard=True
)
inline_kb_start_quest = InlineKeyboardMarkup([
    [InlineKeyboardButton('Пройти квест', callback_data='start_quest')]
])
inline_kb_door = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.DOOR}Левая дверь', callback_data='l_door')],
    [InlineKeyboardButton(f'{emoji.DOOR}Правая дверь', callback_data='r_door')],
    [InlineKeyboardButton(f'{emoji.STOP_BUTTON}Остаться на месте', callback_data='stop')]
])

inline_kb_l_door = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.DRAGON}Сражаться с Драконом', callback_data='dragon')],
    [InlineKeyboardButton(f'{emoji.MAN_RUNNING}Попытаться убежать', callback_data='run')]
])

inline_kb_r_door = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.CROWN}Золотая корона', callback_data='corona')],
    [InlineKeyboardButton(f'{emoji.KITCHEN_KNIFE}Серебрянный кинжал', callback_data='kinzhal')],
    [InlineKeyboardButton(f'{emoji.GREEN_BOOK}Старая книга', callback_data='book')]
])
inline_kb_stop =  InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.STOP_BUTTON}Все равно остаться', callback_data='sstop')],
    [InlineKeyboardButton(f'{emoji.DOOR}Левая дверь', callback_data='l_door')],
    [InlineKeyboardButton(f'{emoji.DOOR}Правая дверь', callback_data='r_door')]
])