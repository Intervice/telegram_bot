from aiogram.fsm.state import State, StatesGroup

class FilmState(StatesGroup):
    name = State()
    description = State()
    rating = State()
    actors = State()

class SearchFilmState(StatesGroup):
    search_by_name = State()
