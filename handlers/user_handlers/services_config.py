# services_config.py

from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass(frozen=True)
class SubService:
    code: str
    title: str

@dataclass(frozen=True)
class Service:
    code: str
    title: str
    subservices: Optional[List[SubService]] = None

# === Категории и подуслуги ===
from typing import Dict

SERVICES_ORDER: Dict[str, Service] = {
"car_order": Service(
    code="car_order",
    title="Заказ авто",
    subservices=[
        SubService("co_korea", "Корея"),
        SubService("co_usa", "США"),
        SubService("co_belarus", "Беларусь"),
        SubService("co_dubai", "Дубай"),
        SubService("co_japan", "Япония"),
        SubService("co_china", "Китай"),
    ],
)}

# Удобные маппинги «code → title»
SERVICE_TITLES_ORDERS: Dict[str, str] = {svc.code: svc.title for svc in SERVICES_ORDER.values()}
SUBSERVICE_TITLES_ORDERS: Dict[str, str] = {
    sub.code: sub.title
    for svc in SERVICES_ORDER.values()
    if svc.subservices
    for sub in svc.subservices
}

SERVICES: Dict[str, Service] = {
    # Детейлинг-мойка — отдельная категория (без подуслуг)
    "detailing_wash": Service(
        code="detailing_wash",
        title="Детейлинг-мойка",
        subservices=None,
    ),

    # Детейлинг двигателя — без подуслуг
    "ex_engine_detailing": Service(
        code="ex-engine-detailing",
        title="Детейлинг двигателя с консервацией",
        subservices=None,
    ),

    # Химчистка — с подуслугами
    "dry_cleaning": Service(
        code="dry_cleaning",
        title="Химчистка салона",
        subservices=[
            SubService("dc_complex_full", "Химчистка КОМПЛЕКСНАЯ (салон + багажник)"),
            SubService("dc_disassembly", "Разбор Химчистка"),
            SubService("dc_textile_seats", "Текстиль. Химчистка сидений."),
            SubService("dc_leather_seats", "Кожа. Химчистка сидений."),
            SubService("dc_single_textile_seat", "Химчистка сиденья ткань."),
            SubService("dc_floor_headliner", "Химчистка напольного покрытия/потолка"),
            SubService("dc_pillars", "Химчистка стоек кузова."),
            SubService("dc_doors", "Химчистка дверей."),
            SubService("dc_trunk_complex", "Химчистка багажника. Комплекс."),
            SubService("dc_ozon", "Озонатор"),
            SubService("dc_rug_mats", "Химчистка ворсовых ковров."),
            SubService("dc_belts", "Химчистка ремней безопасности."),
            SubService("dc_hard_stains", "Удаление трудновыводимых пятен."),
            SubService("dc_floor_strong_spot", "Химчистка пола — 1 место (сильное загрязнение)"),
            SubService("dc_leather_seat_single", "Химчистка сиденья кожа."),
            SubService("dc_discs", "Химчистка дисков"),
        ],
    ),

    # Полировка — с подуслугами
    "polishing": Service(
        code="polishing",
        title="Полировка",
        subservices=[
            SubService("pl_detailing_body", "Детейлинг полировка. Кузов"),
            SubService("pl_one_panel", "Полировка одной детали."),
            SubService("pl_small_scratch", "Полировка мелкой царапины."),
            SubService("pl_lights", "Полировка фар и фонарей."),
            SubService("pl_soft_new_cars", "Мягкая полировка кузова (авто до 3-х месяцев). Кузов"),
            SubService("pl_glass", "Полировка стекла"),
            SubService("pl_interior_complex", "Полировка элементов интерьера. Комплекс"),
            SubService("pl_discs", "Полировка дисков"),
        ],
    ),

    # Плёнка — с подуслугами (кнопка «Записаться» → категории)
    "film": Service(
        code="film",
        title="Плёнка",
        subservices=[
            SubService("fl_risk_zones", "Оклейка зон риска"),
            SubService("fl_full_ppf", "Полная оклейка защитной плёнкой"),
            SubService("fl_full_color_wrap", "Полная оклейка цветной плёнкой"),
        ],
    ),

    # Тонировка — с подуслугами
    "tinting": Service(
        code="tinting",
        title="Тонировка",
        subservices=[
            SubService("tn_rear_half", "Задняя полусфера"),
            SubService("tn_front_half", "Передняя полусфера"),
            SubService("tn_single_window", "Оклейка одного стекла"),
            SubService("tn_all_windows", "Оклейка всех стёкол"),
            SubService("tn_remove_tint", "Снятие тонировки"),
        ],
    ),

    # Дооснащение автомобиля — с подуслугами
    "retrofit": Service(
        code="retrofit",
        title="Дооснащение автомобиля",
        subservices=[
            SubService("rt_carplay", "Установка CarPlay"),
            SubService("rt_ambient_light", "Установка подсветки"),
            SubService("rt_seat_vent", "Установка вентиляции сидений"),
            SubService("rt_heating_wheel_seats", "Установка подогрева руля/сидений"),
            SubService("rt_custom_brake_system", "Изготовление индивидуальной тормозной системы"),
        ],
    ),

    # Доп. услуги — дополнены новыми пунктами
    "extras": Service(
        code="extras",
        title="Доп. услуги",
        subservices=[
            SubService("ex_ceramic_body", "Керамическое покрытие — Кузов"),
            SubService("ex_lkp_sap_bugs", "Чистка ЛКП (тополь, мухи и т.д.)"),
            SubService("ex_fabric_ceramic", "Керамика для ткани (антидождь)"),
            SubService("ex_deep_lkp", "Глубокая чистка ЛКП — Кузов"),
            SubService("ex_metal_inclusions", "Чистка ЛКП от металлических вкраплений — Кузов"),
            SubService("ex_bitumen", "Чистка ЛКП от битума — Кузов"),
            SubService("ex_paint_glue", "Удаление краски и клея"),
            SubService("ex_hard_dirt", "Чистка сложных загрязнений (краска, пена, цемент и т.д.) — Кузов"),
            SubService("ex_soft_leather_cream", "Нежный защитный крем для кожи"),
            SubService("ex_conserve_plastic", "Консервация салона — Пластик"),
            SubService("ex_conserve_leather", "Консервация салона — Кожа"),
            SubService("ex_leather_protect_set", "Нежный защитный крем для кожи. Пропитка"),
            SubService("ex_salon_protect_kit", "Набор защиты салона (сиденья, панель, обшивки, полы, стойки)"),
            SubService("ex_radiator_wash", "Мойка радиатора"),
            SubService("ex_suspension_detailing", "Детейлинг подвески"),

            # Новые доп. услуги из запроса
            SubService("ex_salon_retrim", "Перешив салона"),
            SubService("ex_plastic_restore", "Восстановление пластика"),
            SubService("ex_interior_leather_paint", "Покраска интерьера/кожи"),
        ],
    ),
}

# Удобные маппинги «code → title»
SERVICE_TITLES: Dict[str, str] = {svc.code: svc.title for svc in SERVICES.values()}
SUBSERVICE_TITLES: Dict[str, str] = {
    sub.code: sub.title
    for svc in SERVICES.values()
    if svc.subservices
    for sub in svc.subservices
}
