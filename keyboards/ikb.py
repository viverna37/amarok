from typing import Any

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from handlers.user_handlers.services_config import SERVICES, SERVICES_ORDER


class IKB:
    class Admin:
        @staticmethod
        def get_admin_main_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.row(
                InlineKeyboardButton(text="📝 Рассылка", callback_data="admin_broadcast"),
                InlineKeyboardButton(text="🖼 Рассылка с картинкой", callback_data="admin_broadcast_photo"),
                InlineKeyboardButton(text="➕ Добавить метку", callback_data="add_utm"),
                InlineKeyboardButton(text="📊 Статистика по меткам", callback_data="statistics_utm"),
                InlineKeyboardButton(text="🫂 Пользователи", callback_data="count_people"),
                InlineKeyboardButton(text="Логи, действия", callback_data="admin_logs"),
            )
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_card_keyboard(user_id) -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.row(
                InlineKeyboardButton(text="💳 Списать баллы", callback_data=f"points_{user_id}"),
                # InlineKeyboardButton(text="ℹ️ Вывести полную информацию", callback_data=f"full-info_{user_id}"),
            )
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def admin_cancel():
            builder = InlineKeyboardBuilder()
            builder.row(InlineKeyboardButton(text="❌ Отмена", callback_data="admin_back"))
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def utm_delete_keyboard(data):
            builder = InlineKeyboardBuilder()
            for i in enumerate(data):
                builder.row(
                    InlineKeyboardButton(
                        text=f"🗑 {i[0]}", callback_data=f"utm_delete_{i[1].id}")
                )
            builder.adjust(6)
            builder.row(
                InlineKeyboardButton(
                    text="❌ Выйти", callback_data="admin_back"))
            return builder.as_markup()

    class User:
        @staticmethod
        def get_user_main_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="ℹ️ О нас", callback_data="about_me")
            builder.button(text="📅 Записаться", callback_data="sign_up")
            builder.button(text="🌎 Заказать авто", callback_data="car_order_entry")
            builder.button(text="💬 Связаться с нами", url='https://t.me/amarokdetsam')
            builder.button(text="💸 Что по деньгам? (прайс)", url="https://drive.google.com/file/d/13bdPzMPA0r1Ls3LoE4QRSeczhgGwcjsD/view?usp=drivesdk")
            builder.button(text="📷 Галерея работ", callback_data="gallery")
            builder.button(text="🗺 Как до нас добраться", callback_data="how_to_get")
            builder.button(text="👤 Личный кабинет", callback_data="cabinet")
            builder.button(text="🎮 Лаунж зона", callback_data="lounge")
            builder.button(text="🌐 Наши соц. сети", callback_data="social")
            builder.button(text="🤝 Сотрудничество", callback_data="cooperation")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def cabinet_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="Показать карточку администратору", callback_data="show_card")
            builder.button(text="Пригласить друга", callback_data="invite_friends")
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_invite_friend_keyboard(link) -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(
                text="📤 Отправить другу в чат",
                switch_inline_query=f"Зарегистрируйся по моей ссылке и получи скидку\n{link}"
            )
            builder.button(text="❌ Назад", callback_data="cabinet")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_back_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_sign_up_keyboard():
            builder = InlineKeyboardBuilder()
            builder.button(text="📅 Записаться", callback_data="sign")
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def cooperation_kb():
            builder = InlineKeyboardBuilder()
            builder.button(text="Менеджер", url="https://t.me/amarok_admin")
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_services_for_sign_keyboard() -> InlineKeyboardMarkup:
            """
            Список разделов: Автомойка / Химчистка / Полировка / Доп. услуги
            По 2 в строке.
            callback_data: sign:<service_code>
            """
            builder = InlineKeyboardBuilder()
            for svc in SERVICES.values():
                builder.button(
                    text=svc.title,
                    callback_data=f"sign:{svc.code}"
                )
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)  # две кнопки в ряд
            return builder.as_markup()

        @staticmethod
        def get_subservices_keyboard(service_code: str) -> InlineKeyboardMarkup:
            """
            Список подуслуг для выбранного раздела — по 1 в строке + Назад.
            callback_data: sign_sub:<sub_code>
            """
            builder = InlineKeyboardBuilder()
            service = SERVICES.get(service_code)

            if service and service.subservices:
                for sub in service.subservices:
                    builder.button(
                        text=sub.title,
                        callback_data=f"sign_sub:{sub.code}"
                    )
            # Кнопка назад к разделам
            builder.button(text="⬅️ Назад", callback_data="sign_back")
            builder.adjust(1)  # одна кнопка в строке
            return builder.as_markup()

        @staticmethod
        def get_confirm_sign_up_keyboard() -> InlineKeyboardMarkup:
            """
            Клавиатура подтверждения записи: Подтвердить / Назад
            """
            builder = InlineKeyboardBuilder()
            builder.button(text="✅ Подтвердить", callback_data="done_sign")
            builder.button(text="⬅️ Изменить", callback_data="sign_back")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_car_order_regions_keyboard() -> InlineKeyboardMarkup:
            """
            Первая ступень: список регионов из SERVICES['car_order'].subservices
            """
            builder = InlineKeyboardBuilder()
            builder.button(text="Связаться", url="https://t.me/Romanimportavto")
            builder.button(text="Канал-каталог автомобилей", url="https://t.me/RomanCars1")
            builder.button(text="Как заказать?", callback_data="how_to_order")
            builder.button(text="⬅️ В главное меню", callback_data="back_to_main_menu")
            builder.adjust(1)
            # builder = InlineKeyboardBuilder()
            # car_order = SERVICES_ORDER.get("car_order")
            # if car_order and car_order.subservices:
            #     for sub in car_order.subservices:
            #         builder.button(
            #             text=sub.title,
            #             callback_data=f"car_region:{sub.code}"
            #         )
            # # Добавим «Назад» в один ряд
            # builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            # builder.adjust(1)  # по одному в столбик
            return builder.as_markup()

        @staticmethod
        def get_contact_roma_or_menu_keyboard() -> InlineKeyboardMarkup:
            """
            Третья ступень: после отправки — кнопка в меню и ссылка на Рому.
            Также можно использовать до отправки как «быстрая связь».
            """
            builder = InlineKeyboardBuilder()
            builder.button(text="Связаться", url="https://t.me/Romanimportavto")
            builder.button(text="Канал-каталог автомобилей", url="https://t.me/RomanCars1")
            builder.button(text="⬅️ В главное меню", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def get_cancel_to_menu_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="⬅️ В главное меню", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

    class GalleryKeyboards:
        @staticmethod
        def services_kb():
            services = [
                ("Полировка", "polishing"),
                ("Хим. чистка салона", "dry_cleaning"),
                ("Детейлинг-мойка", "washing"),
                ("Детейлинг-двигателя", "washing_engine"),
            ]
            builder = InlineKeyboardBuilder()
            for name, callback in services:
                builder.button(text=name, callback_data=f"service:{callback}")
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

        @staticmethod
        def navigation_kb(index: int, total: int):
            # Защита от деления на ноль
            total = max(total, 1)
            index = max(0, min(index, total - 1))

            prev_cb = "prev" if index > 0 else "noop"
            next_cb = "next" if index < total - 1 else "noop"

            builder = InlineKeyboardBuilder()
            builder.button(text="⬅️", callback_data=prev_cb)
            builder.button(text=f"{index + 1}/{total}", callback_data="noop")
            builder.button(text="➡️", callback_data=next_cb)
            builder.button(text="❌ Назад", callback_data="back_to_service")

            # одна раскладка для всех кнопок: 3 в первой строке, 1 во второй
            builder.adjust(3, 1)

            return builder.as_markup()

    class HowToGetKeyboard:
        @staticmethod
        def keyboard_kb():
            builder = InlineKeyboardBuilder()
            builder.button(text="🗺 Построить маршрут",
                           url="https://yandex.ru/maps/?rtext=~53.185098,50.151370&rtt=auto")
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()

    class Social:
        @staticmethod
        def get_social_keyboard() -> InlineKeyboardMarkup:
            builder = InlineKeyboardBuilder()
            builder.button(text="📸 Инстаграмм", url="https://www.instagram.com/amarok_detailing?igsh=NjRpZ3JpZml2emN1")
            builder.button(text="👥 Менеджер", url="https://t.me/amarokdetsam")
            builder.button(text="📢 Телеграм канал", url="https://t.me/AmarokDetailing")
            builder.button(text="🌐 Сайт", url="https://detailing-163.ru")
            builder.button(text="📹 Ютуб", url="https://youtube.com/@romanmihailov?si=K7of4usUvJDbbsni")
            builder.button(text="💬 WhatsApp", url="https://wa.me/79277666680")
            builder.button(text="❌ Назад", callback_data="back_to_main_menu")
            builder.adjust(1)
            return builder.as_markup()
