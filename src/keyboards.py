from aiogram.types import (ReplyKeyboardMarkup,
                           KeyboardButton,
                           InlineKeyboardButton,
                           InlineKeyboardMarkup)              

keyboard_main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Каталог")],
    [KeyboardButton(text="Корзина"), KeyboardButton(text="Контакты")]
    
])


inline = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Наш сайт", url="https://geeks.kg")],
    [InlineKeyboardButton(text="Начать игру", callback_data="quiz_start")]
])

# keyboard_main = ReplyKeyboardMarkup(keyboard=[
#     [KeyboardButton(text="Python")],
#     [KeyboardButton(text="Java")],
#     [KeyboardButton(text="JavaScript")]
# ],
# resize_keyboard=True)

# inline =InlineKeyboardMarkup(inline_keyboard=[
#     [InlineKeyboardButton(text="Python", url="https://www.python.org/about/")],
#     [InlineKeyboardButton(text="Java", url="https://www.java.com/ru/")],
#     [InlineKeyboardButton(text="Javascript", url="https://javascript.info/")]
# ])

inline_again = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Играть снова", callback_data="play_again")]
])
