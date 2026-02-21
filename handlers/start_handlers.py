from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, LinkPreviewOptions

from database.db import DataBase
from database.models import *
from keyboards.ikb import IKB

from static.message_texts import MessageTexts

router = Router()


@router.message(F.text.startswith("/start"))
async def start_handler(message: Message, db: DataBase, state: FSMContext, config):
    await db.add_to_db(UserLogs(user_id = message.from_user.id,
    user_name = message.from_user.username,
    action = 'Запустил бота'))
    await state.clear()
    payload = message.text.split(maxsplit=1)[1] if len(message.text.split()) > 1 else None

    user = await db.get_from_db(User, filters={"user_id": message.from_user.id})
    if not user:
        await db.add_to_db(User(
            user_id=message.from_user.id,
            username=message.from_user.username or "Unknown",
            full_name=message.from_user.full_name or "Unknown",

        ))
        await db.add_to_db(UserBalance(user_id=message.from_user.id))

        # Добавим запись в реферальную таблицу, если параметр ref_*
        if payload and payload.startswith("ref_"):
            try:
                referrer_id = int(payload.split("_")[1])
                # Проверим, что реферер существует в БД
                referrer = await db.get_from_db(User, filters={"user_id": referrer_id})
                if referrer:
                    await db.add_to_db(Referral(
                        referrer_id=referrer[0].user_id,
                        referred_id=message.from_user.id,
                        created_at=datetime.utcnow()
                    ))
                # Здесь логика приведенных пользователй
                await message.bot.send_message(referrer_id,
                                               f"У вас новый рефферал @{message.from_user.username}\n <b>Вам доступно +50 баллов на баланс</b>",
                                               reply_markup=IKB.User.get_user_main_keyboard())

            except (IndexError, ValueError):
                pass
        elif payload and payload.startswith("utm_"):
            try:
                utm_id = payload.split("_")[1]
                utm_data = await db.get_from_db(Utm, filters={"id": int(utm_id)})
                await db.update_db(Utm, filters={"id": int(utm_id)},
                                   update_data={"statistics": int(utm_data[0].statistics) + 1})
            except (IndexError, ValueError):
                pass
    if payload and payload.startswith("card_"):
        if message.from_user.id in config.tg_bot.admin_ids:
            try:
                user_id = int(payload.split("_")[1])
                user = (await db.get_from_db(User, filters={"user_id": int(user_id)}))[0]
                user_balance = (await db.get_from_db(UserBalance, filters={"user_id": int(user_id)}))[0]
                await message.answer(f"Ты открыл карточку пользователя {user.full_name} | @{user.username}\nНа его счету: {user_balance.balance} баллов", reply_markup=IKB.Admin.get_card_keyboard(user_id))
                return
            except (IndexError, ValueError):
                await message.answer("Произошла ошибка при открытии карточки")
    await message.answer(MessageTexts.start_message, reply_markup=IKB.User.get_user_main_keyboard(),
        link_preview_options=LinkPreviewOptions(is_disabled=True))
