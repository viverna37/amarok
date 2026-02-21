from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto, FSInputFile

from database.db import DataBase
from database.models import UserLogs
from keyboards.ikb import IKB

router = Router()
PHOTO1 =  FSInputFile("media/photos/social.png")  # можешь подставить file_id или URL

@router.callback_query(F.data == "social")
async def how_to_get(callback_query: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback_query.from_user.id,
    user_name = callback_query.from_user.username,
    action = 'Нажал кнопку "Соц. сети"'))
    text = (
        """
        <b>📱 Мы в социальных сетях</b>

Присоединяйтесь к нашему сообществу! Здесь вы найдете:    
        """
    )

    await callback_query.message.edit_media(
        media=InputMediaPhoto(
            media=PHOTO1,   # или просто file_id/URL
            caption=text,
            parse_mode="HTML"
        ),
        reply_markup=IKB.Social.get_social_keyboard()
    )