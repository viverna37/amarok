from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.types.input_file import FSInputFile

from database.db import DataBase
from database.models import UserLogs
from keyboards.ikb import IKB

router = Router()
photo = FSInputFile("media/photos/about_me.png")  # замени на file_id или URL при необходимости


@router.callback_query(F.data == "about_me")
async def about_me(callback: CallbackQuery, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "О нас"'))
    caption = ("""
    <b>Amarok 2.0</b>

Почему 2.0? Потому что это наша вторая студия — первая просто перестала нас вмещать 🙂
Мы выросли. И теперь готовы делать ещё больше классных тачек ещё круче.

<b>Этот проект мы строили сами</b> — три месяца почти без сна, с руками в пыли и головой в идеях. Каждый уголок студии прошёл через наши руки. Тут — наш характер, наш подход, наш вкус к деталям.

Ребята, которые здесь работают, не просто «в теме». <b>Машины — это их жизнь.</b> Они знают, где ваша машина скажет «спасибо»

Amarok — это студия, где <b>каждый автомобиль — как своя история.</b> Мы используем премиум-химию, не халтурим и отвечаем за свою работу. Всегда. С гарантией.

Заезжай — познакомимся ближе.

Amarok team 💚

В меню можно ознакомиться с услугами / ценами / примерами работ / лаунж зоной / интерьером и записаться на услуги! ⬇️
    """
    )

    await callback.message.edit_media(
        media=InputMediaPhoto(
            media=photo,
            caption=caption,
            parse_mode="HTML"
        ),
        reply_markup=IKB.User.get_back_keyboard()
    )
