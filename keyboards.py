from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram.types import ReplyKeyboardRemove, KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardMarkup
from data import get_films

buttons = ["button1", "button2", "button3", "button4"]

def create_keyboard_reply() -> ReplyKeyboardMarkup:
    data = get_films()
    builder = ReplyKeyboardBuilder()
    for film in data:
        builder.add(KeyboardButton(text=film["name"]))
    builder.adjust(2)
    return builder.as_markup()

def create_keyboard_inline() -> InlineKeyboardMarkup:
    data = get_films()
    builder = InlineKeyboardBuilder()
    for film in data:
        builder.button(text=film["name"], callback_data=f"film_{film['name'].lower()}")
    builder.adjust(2, repeat=True)
    return builder.as_markup()
