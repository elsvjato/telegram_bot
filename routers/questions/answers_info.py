from aiogram.fsm.state import StatesGroup, State

class AnswersInfo(StatesGroup):
    starting_city = State()
    date = State()
    number = State()
