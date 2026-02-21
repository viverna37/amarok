from aiogram import Router, F
from aiogram.types import CallbackQuery, LinkPreviewOptions

from database.db import DataBase
from database.models import UserLogs
from keyboards.ikb import IKB

from static.message_texts import MessageTexts

router = Router()




@router.callback_query(F.data == "back_to_main_menu")
async def about_me(callback: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Назад"'))
    try:
        await callback.message.edit_text(MessageTexts.start_message, reply_markup=IKB.User.get_user_main_keyboard(),
        link_preview_options=LinkPreviewOptions(is_disabled=True))
    except:
        await callback.message.delete()
        await callback.message.answer(MessageTexts.start_message, reply_markup=IKB.User.get_user_main_keyboard(),
        link_preview_options=LinkPreviewOptions(is_disabled=True))
