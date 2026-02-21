from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile, InputMediaVideo  # <<< важно: InputMediaVideo

from database.db import DataBase
from database.models import UserLogs
from keyboards.ikb import IKB

router = Router()

# Можно локальный файл, file_id или URL
VIDEO = FSInputFile("media/photos/IMG_0491.mp4")  # лучше mp4; можно подставить file_id/URL

@router.callback_query(F.data == "lounge")
async def how_to_get(callback_query: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback_query.from_user.id,
    user_name = callback_query.from_user.username,
    action = 'Нажал кнопку "Лаунж зона"'))
    caption = (
        "🎮 Лаунж зона\n\n"

"<i>Максимальный комфорт.\n\n Кофе, холодильник с охлажденными напитками, игровая приставка - ХВОХ, тишина, мягкие диваны, кондиционер.</i>"
    )

    await callback_query.message.edit_media(
        media=InputMediaVideo(
            media=VIDEO,                # file_id/URL/FSInputFile
            caption=caption,
            parse_mode="HTML",
            supports_streaming=True     # опционально для стриминга
            # duration=..., wid
            # ,th=..., height=...  # опционально, если знаешь метаданные
        ),
        reply_markup=IKB.User.get_back_keyboard()
    )
