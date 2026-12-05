import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s | %(filename)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("bot_logging.log", "w", encoding="utf-8")
    ]
)

logger = logging.getLogger(__name__)

from aiogram.fsm.context import FSMContext
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, KeyboardButton, CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from pydantic import ValidationError
import asyncio

from commands import (bot_commands_list, START_COMMAND, HELP_COMMAND, FILMS_COMMAND, 
                      ADD_FILMS_COMMAND, SEARCH_FILM_COMMAND)
from keyboards import create_keyboard_reply, create_keyboard_inline
from data import get_films, add_film
from models import FilmModel
from states import FilmState, SearchFilmState

TOKEN= "8634702881:AAF32Bzz5TYyW6kFGWOVZmPWr4JCip7IZXM"

dp = Dispatcher()

@dp.message(START_COMMAND)
async def start_command_func(message: Message):
    logger.info("User types /start command")
    await message.answer(f"Hello, \"{message.from_user.username}\"")

@dp.message(HELP_COMMAND)
async def help_command(message: Message):
    await message.answer("help command", reply_markup=create_keyboard_inline())

@dp.message(SEARCH_FILM_COMMAND)
async def search_film_by_name(message: Message, state: FSMContext):
    await message.anwer("Введи назву для пошуку")
    await state.set_state(SearchFilmState.search_by_name)
    # 1. Користувач пише команду /search_film
    # 2. Бот пише: Введи назву для пошуку
    # 3. Користувач вводить
    # 4. Бот виводить результат пошуку

@dp.message(ADD_FILMS_COMMAND)
async def add_film_handler(message: Message, state: FSMContext):
    await state.set_state(FilmState.name)
    await message.answer("Введи назву фільму:")

@dp.message(SearchFilmState.search_by_name)
async def search_film_by_name(message: Message, state: FSMContext):
    prompt = message.text
    all_films = get_films()
    for film in all_films:
        if prompt.strip().lower() in film["name"].lower():
            await message.answer(f"Фільм знайдено: {film}")
            break
    else:
        await message.answer("Фільм не знайдено")
    await state.clear()

@dp.message(FilmState.name)
async def add_film_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(FilmState.description)
    await message.answer("Введи опис фільму:")
    
@dp.message(FilmState.description)
async def add_film_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await state.set_state(FilmState.rating)
    await message.answer("Введи рейтинг фільму:")
    
@dp.message(FilmState.rating)
async def add_film_rating(message: Message, state: FSMContext):
    await state.update_data(rating=message.text)
    await state.set_state(FilmState.actors)
    await message.answer("Введи акторів фільму:")
    
@dp.message(FilmState.actors)
async def add_film_actors(message: Message, state: FSMContext):
    await state.update_data(actors=message.text.split())
    film_data = await state.get_data() # film_data це словник
    await state.clear()
    await message.answer(f"Ось інформація про фільм: {film_data}")
    try:
        new_film = FilmModel(**film_data).model_dump()
    except ValidationError:
        await message.answer("Не правильно введені дані для фільму")
        return
    add_film(new_film)
    await message.answer("Фільм успішно додано")
    
    # 1. Зробити поетапний запис інформації про фільм, який користувач хоче додати
    # 2. Використати модель для валідації (перевірки) інформації про фільм
    # 3. Зробити функцію add_film в файлі data.py, 
    # яка буде приймати словник з фільмом і додавати до data.json

    
@dp.message(FILMS_COMMAND)
async def film_command(message: Message):
    await message.answer("film command", reply_markup=create_keyboard_reply())

# 1. Я пишу /add_film
# 2. Відповідає: Введи назву (встановлює етап назви)
# 3. Я вводжу назву фільму
# 4. Бот зберігає назву, і пише: введи опис (встановлює етап опису)



# Обробка ReplyKeyboard
@dp.message()
async def all_message(message: Message):
    data = get_films()
    for film in data:
        if message.text == film["name"]:
            # await message.answer(str(film))
            await message.answer_photo(film["poster"], "Опис фото")         
            break
    else:
        await message.answer("Фільм не знайдено")
        
# Обробка InlineKeyboard
@dp.callback_query(F.data.startswith("film_"))
async def callback_handler(callback: CallbackQuery):
   await callback.message.answer(callback.data)
   await callback.answer()
   
    
async def main():
    bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await bot.set_my_commands([com for com in bot_commands_list])
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main())