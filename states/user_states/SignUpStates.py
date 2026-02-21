from aiogram.fsm.state import StatesGroup, State


class SignUpStates(StatesGroup):
    choosing_service = State()
    choosing_subservice = State()  # NEW: выбор подуслуги (если есть)
    entering_phone = State()
    entering_date = State()
    entering_time = State()
    confirming = State()
