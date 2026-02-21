from aiogram.fsm.state import StatesGroup, State


class GalleryStates(StatesGroup):
    choosing_service = State()
    viewing_gallery = State()