from aiogram import Router, F
from aiogram.types import Message

from keyboards.ikb import IKB

router = Router()

@router.message(F.text == "/admin")
async def admin(message: Message, config):
    if message.from_user.id in config.tg_bot.admin_ids:
        await message.answer("👨‍💻 Админ-панель\nВыберите действие:",
                             reply_markup=IKB.Admin.get_admin_main_keyboard())