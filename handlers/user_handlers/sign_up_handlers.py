from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

import config
from database.db import DataBase
from database.models import User, UserLogs
from keyboards.ikb import IKB
from keyboards.rkb import RKB
from states.user_states.SignUpStates import SignUpStates

from .services_config import SERVICES, SERVICE_TITLES, SUBSERVICE_TITLES

router = Router()

@router.callback_query(F.data == "sign_up")
async def sign_up_entry(callback: CallbackQuery, state: FSMContext, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Записаться"'))

    await callback.message.edit_text(
        "Выберите раздел услуги",
        reply_markup=IKB.User.get_services_for_sign_keyboard(),
    )
    await state.set_state(SignUpStates.choosing_service)


@router.callback_query(SignUpStates.choosing_service, F.data == "sign_back")
async def sign_back_to_categories(callback: CallbackQuery, state: FSMContext):
    # Возвращаемся к списку разделов
    await callback.message.edit_text(
        "Выберите раздел услуги",
        reply_markup=IKB.User.get_services_for_sign_keyboard(),
    )
    await state.set_state(SignUpStates.choosing_service)


@router.callback_query(SignUpStates.choosing_service, F.data.startswith("sign:"))
async def service_chosen(callback: CallbackQuery, state: FSMContext, db: DataBase):
    service_code = callback.data.split(":", 1)[1]
    await state.update_data(service_code=service_code, subservice_code=None)

    service = SERVICES.get(service_code)

    # Если у категории есть подуслуги — предлагаем выбрать подуслугу
    if service and service.subservices:
        await callback.message.edit_text(
            f"Раздел: <b>{service.title}</b>\nВыберите конкретную услугу:",
            reply_markup=IKB.User.get_subservices_keyboard(service_code),
        )
        await state.set_state(SignUpStates.choosing_subservice)
        return

    # Иначе — проверяем телефон и идём к дате
    user_list = await db.get_from_db(User, filters={'user_id': callback.from_user.id})
    user = user_list[0] if user_list else None

    if user and user.number_phone:
        await callback.message.edit_text("Введи желаемую дату", reply_markup=None)
        await state.set_state(SignUpStates.entering_date)
    else:
        await callback.message.answer(
            "Отправь свой номер телефона по кнопке ниже",
            reply_markup=RKB.User.get_keyboard(),
        )
        await state.set_state(SignUpStates.entering_phone)


@router.callback_query(SignUpStates.choosing_subservice, F.data == "sign_back")
async def subservice_back(callback: CallbackQuery, state: FSMContext):
    # Назад к категориям
    await callback.message.edit_text(
        "Выберите раздел услуги",
        reply_markup=IKB.User.get_services_for_sign_keyboard(),
    )
    await state.set_state(SignUpStates.choosing_service)


@router.callback_query(SignUpStates.choosing_subservice, F.data.startswith("sign_sub:"))
async def subservice_chosen(callback: CallbackQuery, state: FSMContext, db: DataBase):
    sub_code = callback.data.split(":", 1)[1]
    await state.update_data(subservice_code=sub_code)

    # Проверяем телефон и идём к дате
    user_list = await db.get_from_db(User, filters={'user_id': callback.from_user.id})
    user = user_list[0] if user_list else None

    if user and user.number_phone:
        await callback.message.edit_text("Введи желаемую дату", reply_markup=None)
        await state.set_state(SignUpStates.entering_date)
    else:
        await callback.message.answer(
            "Отправь свой номер телефона по кнопке ниже",
            reply_markup=RKB.User.get_keyboard(),
        )
        await state.set_state(SignUpStates.entering_phone)


@router.message(SignUpStates.entering_phone, F.contact)
async def process_contact(message: Message, state: FSMContext, db: DataBase):
    contact = message.contact
    if contact.user_id == message.from_user.id:
        await db.update_db(
            User,
            filters={"user_id": contact.user_id},
            update_data={"number_phone": contact.phone_number},
        )
        await message.answer("Введи желаемую дату", reply_markup=types.ReplyKeyboardRemove())
        await state.set_state(SignUpStates.entering_date)
    else:
        await message.answer("Пожалуйста, отправь свой контакт через кнопку")


@router.message(SignUpStates.entering_date, F.text)
async def process_date(message: Message, state: FSMContext):
    await state.update_data(date=message.text)
    await message.answer("Введи желаемое время")
    await state.set_state(SignUpStates.entering_time)


@router.message(SignUpStates.entering_time, F.text)
async def process_time(message: Message, state: FSMContext):
    await state.update_data(time=message.text)
    data = await state.get_data()

    service_code = data.get("service_code")
    sub_code = data.get("subservice_code")

    service_title = SERVICE_TITLES.get(service_code, "Не выбрано")
    sub_title = SUBSERVICE_TITLES.get(sub_code) if sub_code else None

    date = data.get("date", "Не указано")
    time = data.get("time", "Не указано")

    lines = [
        "Проверь данные перед записью:",
        f"📌 Раздел: {service_title}",
    ]
    if sub_title:
        lines.append(f"📎 Услуга: {sub_title}")
    lines.extend([
        f"📅 Дата: {date}",
        f"⏰ Время: {time}",
        "\nПодтвердить запись?",
    ])

    await message.answer("\n".join(lines), reply_markup=IKB.User.get_confirm_sign_up_keyboard())
    await state.set_state(SignUpStates.confirming)


@router.callback_query(SignUpStates.confirming, F.data == "sign_back")
async def confirm_back(callback: CallbackQuery, state: FSMContext):
    # Возврат к выбору раздела (можно усложнить, вернув к подуслуге, если была выбрана)
    data = await state.get_data()
    service_code = data.get("service_code")

    service = SERVICES.get(service_code)
    if service and service.subservices:
        await callback.message.edit_text(
            f"Раздел: <b>{service.title}</b>\nВыберите конкретную услугу:",
            reply_markup=IKB.User.get_subservices_keyboard(service_code),
        )
        await state.set_state(SignUpStates.choosing_subservice)
        return

    await callback.message.edit_text(
        "Выберите раздел услуги",
        reply_markup=IKB.User.get_services_for_sign_keyboard(),
    )
    await state.set_state(SignUpStates.choosing_service)


@router.callback_query(SignUpStates.confirming, F.data == "done_sign")
async def confirm_sign(callback: CallbackQuery, state: FSMContext, config: config.Config, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Подтвердить заявку"'))
    user_id = callback.from_user.id
    data = await state.get_data()

    # Телефон и имя пользователя
    user_list = await db.get_from_db(User, filters={'user_id': user_id})
    user = user_list[0] if user_list else None

    number_phone = user.number_phone if user and user.number_phone else "не указан"
    username = f"@{callback.from_user.username}" if callback.from_user.username else "не указан"

    service_code = data.get("service_code")
    sub_code = data.get("subservice_code")
    service_title = SERVICE_TITLES.get(service_code, "не выбрано")
    sub_title = SUBSERVICE_TITLES.get(sub_code) if sub_code else None

    date = data.get("date", "не указана")
    time = data.get("time", "не указано")

    text_lines = [
        "📬 <b>Новая заявка</b>",
        "",
        f"<b>Раздел:</b> {service_title}",
    ]
    if sub_title:
        text_lines.append(f"<b>Услуга:</b> {sub_title}")
    text_lines.extend([
        f"<b>Дата:</b> {date}",
        f"<b>Время:</b> {time}",
        f"<b>Телефон:</b> {number_phone}",
        f"<b>Пользователь:</b> {username}",
    ])

    await callback.bot.send_message(config.tg_bot.channel_id, "\n".join(text_lines))
    await callback.message.edit_text("🙏 Спасибо за заявку! Наш администратор скоро свяжется с вами для подтверждения записи.")

    await state.clear()

