
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
from aiogram.filters import StateFilter

from database.db import DataBase
from database.models import User, UserBalance


router = Router()


@router.callback_query(F.data.startswith("points_"))
async def start_broadcast(callback: CallbackQuery, state: FSMContext, config):
    await state.set_state("points_waiting")
    user_id = callback.data.split("_")[1]
    await state.update_data(user_id=user_id)

    await callback.message.edit_text("Какое кол-во баллов требуется списать?")

@router.message(StateFilter("points_waiting"), F.text)
async def start_broadcast(message: Message, state: FSMContext, db: DataBase):
    user_id = int((await state.get_data()).get("user_id"))
    user_balance = (await db.get_from_db(UserBalance, filters={"user_id": int(user_id)}))[0]
    await db.update_db(UserBalance, filters={"user_id": int(user_id)}, update_data={"balance": user_balance.balance-int(message.text)})
    await state.clear()
    await message.answer("Списал бонусы у пользователя")

