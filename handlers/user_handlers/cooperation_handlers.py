import io

import qrcode
from aiogram import Router, F
from aiogram.types import CallbackQuery, BufferedInputFile, InputMediaPhoto, FSInputFile

from database.db import DataBase
from database.models import Referral, UserBalance, User, UserLogs
from keyboards.ikb import IKB

router = Router()

photo = FSInputFile("media/photos/cooperation.png")  # замени на file_id или URL при необходимости


@router.callback_query(F.data == "cooperation")
async def cabinet(callback: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Сотрудничество"'))
    caption = """
Готовы обсудить:

•Бартер – взаимовыгодный обмен услугами и ресурсами

•Коллаборации – совместные проекты с брендами и мастерами

•Эксклюзивные линейки – разработка продуктов для детейлинга

•Тестирование инноваций – новые материалы и технологии

•Образовательные ивенты – мастер-классы и воркшопы

Создадим крутые проекты вместе!

Ваши идеи + наша экспертиза = идеальный результат, жмите на кнопку «менеджер» чтобы связаться! 

Amarok team 💚"""
    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo,
            caption=caption,
            parse_mode="HTML"
        ),
        reply_markup=IKB.User.cooperation_kb())
