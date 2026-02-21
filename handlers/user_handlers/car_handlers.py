# handlers/car_order_handlers.py
from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, FSInputFile, InputMediaPhoto
from aiogram.fsm.context import FSMContext

import config
from database.db import DataBase
from database.models import User, UserLogs
from keyboards.ikb import IKB
from .services_config import SUBSERVICE_TITLES, SUBSERVICE_TITLES_ORDERS  # для красивого имени региона
from states.user_states.CarOrderStates import CarOrderStates

router = Router()
PHOTO1 =  FSInputFile("media/photos/car.JPEG")  # можешь подставить file_id или URL

# Точка входа из главного меню по кнопке "Заказать авто"
@router.callback_query(F.data == "car_order_entry")
async def car_order_entry(cb: CallbackQuery, state: FSMContext, db: DataBase):
    await db.add_to_db(UserLogs(user_id = cb.from_user.id,
    user_name = cb.from_user.username,
    action = 'Нажал кнопку "Заказать авто"'))
    await cb.message.edit_media(
        media=InputMediaPhoto(
            media=PHOTO1,  # или просто file_id/URL
            caption="Пользуйся кнопками ниже",
            parse_mode="HTML"
        ),
        reply_markup=IKB.User.get_car_order_regions_keyboard()
    )


@router.callback_query(F.data == "how_to_order")
async def car_order_region_chosen(cb: CallbackQuery, state: FSMContext):
    await cb.message.edit_caption(caption=
        """
Меня зовут Роман, я — основатель <b>Amarok Detailing</b> и занимаюсь автоподбором более 7 лет.

<blockquote>Работаю с автомобилями из США, Европы, ОАЭ, Китая и Кореи.

Прямые поставки, без лишних наценок!

Личные встречи в Москве и Самаре.
Доставка по всей России.</blockquote>

<b>Как заказать автомобиль?</b>

<b>Напишите мне в личное сообщение:</b>
Критерии выбора автомобиля (цвет, двигатель, модель и т.д.)
Бюджет на покупку.
Пожелания по комплектации.

<b>Обсуждение деталей:</b> После получения ваших данных, я связываюсь с вами для уточнения всех деталей.

<b>Заключение договора:</b> Если всё устраивает, заключаем договор. Вы оплачиваете депозит на поиск автомобиля.

<b>Поиск и проверка автомобиля:</b> После того как мы найдем подходящий автомобиль, мы покажем его вам, проведём дополнительные проверки и осмотр.

<b>Покупка и доставка:</b> Если автомобиль соответствует вашим и нашим ожиданиям, мы выкупаем его и доставляем в любой город России.""",
        reply_markup=IKB.User.get_car_order_regions_keyboard()
    )



# Шаг 1: выбор региона (страны)
@router.callback_query(CarOrderStates.choosing_region, F.data.startswith("car_region:"))
async def car_order_region_chosen(cb: CallbackQuery, state: FSMContext):
    sub_code = cb.data.split(":", 1)[1]
    await state.update_data(region_sub_code=sub_code)

    region_title = SUBSERVICE_TITLES_ORDERS.get(sub_code, "Регион не распознан")
    await cb.message.edit_text(
        (
            f"Регион: <b>{region_title}</b>\n\n"
            "Теперь опишите ваш запрос: марка/модель, бюджет, год, пробег, комплектация, сроки и любые важные детали.\n\n"
            "Если нужно быстро — можно сразу связаться с менеджером Ромой по кнопке ниже."
        ),
        reply_markup=IKB.User.get_back_keyboard(),
        parse_mode="HTML"
    )
    await state.set_state(CarOrderStates.entering_text)


# Шаг 2: пользователь присылает свободный текст
@router.message(CarOrderStates.entering_text, F.text)
async def car_order_text_received(msg: Message, state: FSMContext, db: DataBase, config: config.Config):
    user_text = msg.text.strip()
    await state.update_data(request_text=user_text)
    data = await state.get_data()

    # Подготовим данные для админ-канала
    user_id = msg.from_user.id
    user_list = await db.get_from_db(User, filters={'user_id': user_id})
    user = user_list[0] if user_list else None

    number_phone = user.number_phone if (user and user.number_phone) else "не указан"
    username = f"@{msg.from_user.username}" if msg.from_user.username else "не указан"

    sub_code = data.get("region_sub_code")
    region_title = SUBSERVICE_TITLES.get(sub_code, "Не указано")
    request_text = data.get("request_text", "")

    lines = [
        "🚗 <b>Заявка — Заказ авто</b>",
        f"<b>Регион:</b> {region_title}",
        f"<b>Запрос:</b> {request_text}",
        f"<b>Телефон:</b> {number_phone}",
        f"<b>Пользователь:</b> {username}",
    ]

    # Шаг 3: отправка в канал
    await msg.bot.send_message(
        chat_id=config.tg_bot.channel_id,
        text="\n".join(lines),
        parse_mode="HTML"
    )

    # Уведомим пользователя + дадим кнопки
    await msg.answer(
        "🙏 Спасибо! Мы получили вашу заявку. Менеджер свяжется с вами. "
        "Также вы можете позвонить менеджеру:  +7 (995) 098-99-51\nИли написать по кнопке ниже",
        reply_markup=IKB.User.get_contact_roma_or_menu_keyboard()
    )

    # Завершим сценарий
    await state.clear()
