import os
from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, FSInputFile, InputMediaPhoto
from aiogram.fsm.context import FSMContext
from aiogram.exceptions import TelegramBadRequest

from database.db import DataBase
from database.models import UserLogs
from keyboards.ikb import IKB
from states.user_states.GalleryStates import GalleryStates

router = Router()

ALLOWED_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
SERVICE_TITLES = {
    "polishing": "Полировка",
    "dry_cleaning": "Хим. чистка салона",
    "washing": "Детейлинг-мойка",
    "washing_engine": "Детейлинг-двигателя",
}

def _safe_list_images(path: str) -> list[str]:
    if not os.path.isdir(path):
        return []
    names = []
    for name in os.listdir(path):
        ext = os.path.splitext(name)[1].lower()
        if ext in ALLOWED_EXTS and not name.startswith("."):
            names.append(name)
    names.sort()
    return names

async def _gather(state: FSMContext):
    data = await state.get_data()
    service: str = data["service"]
    index: int = data.get("index", 0)
    path = os.path.join("media", service)
    images = _safe_list_images(path)
    return service, index, path, images

# --- Handlers ---

@router.callback_query(F.data == "back_to_service")
async def back_to_service_handler(callback: CallbackQuery, state: FSMContext):
    await state.set_state(GalleryStates.choosing_service)
    try:
        await callback.message.delete()
    except TelegramBadRequest:
        pass
    await callback.message.answer(
        text="Выберите услугу:",
        reply_markup=IKB.GalleryKeyboards.services_kb()
    )
    await callback.answer()

@router.callback_query(F.data == "gallery")
async def gallery_entry(callback: CallbackQuery, state: FSMContext, db: DataBase):
    await db.add_to_db(UserLogs(user_id = callback.from_user.id,
    user_name = callback.from_user.username,
    action = 'Нажал кнопку "Галерея работ"'))
    await state.set_state(GalleryStates.choosing_service)
    await callback.message.edit_text("Выберите услугу:", reply_markup=IKB.GalleryKeyboards.services_kb())

@router.callback_query(F.data.startswith("service:"))
async def service_chosen(callback: CallbackQuery, state: FSMContext):
    service_code = callback.data.split(":")[1]
    await state.update_data(service=service_code, index=0)
    await state.set_state(GalleryStates.viewing_gallery)
    # Первое сообщение — отправляем фото (не edit_media)
    await send_gallery_image(callback.message, state, edit=False)

@router.callback_query(F.data.in_(["prev", "next"]))
async def gallery_navigation(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    index = data.get("index", 0)

    # Пересчёт индекса
    if callback.data == "prev":
        index = max(0, index - 1)
    elif callback.data == "next":
        index += 1

    await state.update_data(index=index)
    await send_gallery_image(callback.message, state, edit=True)
    await callback.answer()

# --- Image Sender ---

async def send_gallery_image(message: Message, state: FSMContext, edit: bool = False):
    service, index, path, images = await _gather(state)

    if not images:
        await message.answer("Изображения не найдены для этой услуги.")
        return

    # Корректируем индекс в границах
    if index >= len(images):
        index = len(images) - 1
        await state.update_data(index=index)

    file_path = os.path.join(path, images[index])
    photo = FSInputFile(file_path)
    caption = (
        f"Услуга: {SERVICE_TITLES.get(service, service)}\n"
        f"Изображение: {index + 1} из {len(images)}"
    )

    kb = IKB.GalleryKeyboards.navigation_kb(index=index, total=len(images))

    if edit:
        try:
            await message.edit_media(
                media=InputMediaPhoto(media=photo, caption=caption),
                reply_markup=kb
            )
        except TelegramBadRequest:
            # если предыдущее сообщение было не с медиа — отправим новое
            await message.answer_photo(photo=photo, caption=caption, reply_markup=kb)
    else:
        await message.answer_photo(photo=photo, caption=caption, reply_markup=kb)
