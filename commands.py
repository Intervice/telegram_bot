from aiogram.filters import Command
from aiogram.types.bot_command import BotCommand

START_COMMAND = Command("start")
START_BOTCOMMAND = BotCommand(command="start", description="Почати розмову")

HELP_COMMAND = Command("help")
HELP_BOTCOMMAND = BotCommand(command="help", description="Список команд")

FILMS_COMMAND = Command("films")
FILMS_BOTCOMMAND = BotCommand(command="films", description="Список фільмів")

ADD_FILMS_COMMAND = Command("add_films")
ADD_FILMS_BOTCOMMAND = BotCommand(command="add_films", description="Додати фільм")

SEARCH_FILM_COMMAND = Command("search_film")
SEARCH_FILM_BOTCOMMAND = BotCommand(command="search_film", description="Знайти фільм за назвою")


bot_commands_list = [START_BOTCOMMAND, HELP_BOTCOMMAND, FILMS_BOTCOMMAND,
                     ADD_FILMS_BOTCOMMAND, SEARCH_FILM_BOTCOMMAND]