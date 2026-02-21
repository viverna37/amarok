from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile, InputMediaPhoto

from database.db import DataBase
from database.models import UserLogs
from keyboards.ikb import IKB

router = Router()

PHOTO1 = FSInputFile("media/photos/how_to_get.png")  # можешь подставить file_id или URL

@router.callback_query(F.data == "how_to_get")
async def how_to_get(callback_query: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback_query.from_user.id,
    user_name = callback_query.from_user.username,
    action = 'Нажал кнопку "Как добраться?"'))
    text = (
        """
        <b>Как до нас добраться:</b>

К студии удобный подъезд как и с центра города (ориентир т.ц Гудок), так и со стороны ул.Дзержинского) 

<b>Адрес:</b>
г. Самара, улица Горная, 6к2 

Для быстрого построения маршрута, воспользуйся кнопкой ниже 👇

<b>График работы:</b>
•Пн-Пт: с 9:00 до 19:00
•Сб-Вс: с 10:00 до 19:00

Заезжайте!💚"""
    )

    await callback_query.message.edit_media(
        media=InputMediaPhoto(
            media=PHOTO1,   # или просто file_id/URL
            caption=text,
            parse_mode="HTML"
        ),
        reply_markup=IKB.HowToGetKeyboard.keyboard_kb()
    )