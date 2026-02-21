import io

import qrcode
from aiogram import Router, F
from aiogram.types import CallbackQuery, BufferedInputFile, InputMediaPhoto, FSInputFile

from database.db import DataBase
from database.models import Referral, UserBalance, User, UserLogs
from keyboards.ikb import IKB

router = Router()

PHOTO1 = FSInputFile("media/photos/cabinet.png")  # можешь подставить file_id или URL


@router.callback_query(F.data == "cabinet")
async def cabinet(callback: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Кабинет"'))
    user_balance = await db.get_from_db(UserBalance, filters={"user_id": callback.from_user.id})
    user_balance = user_balance[0].balance
    user_data = (await db.get_from_db(User, filters={"user_id": callback.from_user.id}))[0]
    reff_data = await db.get_from_db(Referral, filters={"referrer_id": callback.from_user.id})
    text = f"""
<b>Ваш личный кабинет</b>  

<b>Дата регистрации:</b> {user_data.created_at.strftime('%d/%m/%Y %H:%M')}
<b>Номер телефона:</b> {user_data.number_phone if user_data.number_phone else 'Не заполнено'}
<b>Приглашённые друзья:</b> {len(reff_data)}
<b>Баланс:</b> {user_balance} ₽"""

    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=PHOTO1,   # или просто file_id/URL
            caption=text,
            parse_mode="HTML"
        ), reply_markup=IKB.User.cabinet_keyboard()
    )

@router.callback_query(F.data == "invite_friends")
async def cabinet(callback: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Пригласить друзей"'))
    bot_data = await callback.bot.get_me()
    link = f"https://t.me/{bot_data.username}?start=ref_{callback.from_user.id}"
    await callback.message.delete()
    await callback.message.answer(
        f"""
<b>🎁 Пригласи друзей и получи бонусы!</b>

Вот твоя персональная ссылка для приглашения:

{link}

<b>Как это работает:</b>
1. Отправь ссылку другу
2. Друг регистрируется в боте
3. Ты получаешь <b>100 бонусных ₽</b> на баланс за каждого приглашённого!""",
        reply_markup=IKB.User.get_invite_friend_keyboard(link))

@router.callback_query(F.data == "show_card")
async def cabinet(callback: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Показать карточку администратору"'))
    utm_param = f"card_{callback.from_user.id}"
    bot_data = await callback.bot.get_me()
    link = f"https://t.me/{bot_data.username}?start={utm_param}"

    # Генерация QR
    qr_img = qrcode.make(link)
    buf = io.BytesIO()
    qr_img.save(buf, format='PNG')
    buf.seek(0)

    qr_bytes = buf.getvalue()
    file = BufferedInputFile(qr_bytes, filename="qr.png")

    media = InputMediaPhoto(
        media=file,
        caption=(
            "🪪 Вот твоя карточка:\n\n"
            "Покажи её администратору для списания баллов при наличии."
        )
    )

    await callback.message.edit_media(media=media, reply_markup=IKB.User.get_back_keyboard())
