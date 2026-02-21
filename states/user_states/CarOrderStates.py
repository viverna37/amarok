# states/user_states/CarOrderStates.py
from aiogram.fsm.state import StatesGroup, State

class CarOrderStates(StatesGroup):
    choosing_region = State()
    entering_text = State()
