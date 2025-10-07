"""
Утилиты для админ-панели управления продуктами
"""

import logging
from typing import List, Optional, Tuple
from models import Product


async def get_all_products() -> List[Product]:
    """Получить все продукты из базы данных"""
    try:
        products = await Product.all().order_by('id')
        return products
    except Exception as e:
        logging.error(f"Ошибка при получении продуктов: {e}")
        return []


async def get_product_by_id(product_id: int) -> Optional[Product]:
    """Получить продукт по ID"""
    try:
        product = await Product.get_or_none(id=product_id)
        return product
    except Exception as e:
        logging.error(f"Ошибка при получении продукта {product_id}: {e}")
        return None


async def add_product(name: str, price: float) -> Optional[Product]:
    """Добавить новый продукт в базу данных"""
    try:
        product = await Product.create(
            name=name,
            price=price,
            is_active=True,
            # Устанавливаем значения по умолчанию для остальных полей
            description="",
            color="",
            brand="",
            category="",
            material="",
            water_resistance="",
            type=""
        )
        logging.info(f"Продукт '{name}' добавлен с ID {product.id}")
        return product
    except Exception as e:
        logging.error(f"Ошибка при добавлении продукта '{name}': {e}")
        return None


async def update_product_status(product_id: int, is_active: bool) -> bool:
    """Обновить статус активности продукта"""
    try:
        product = await Product.get_or_none(id=product_id)
        if product:
            product.is_active = is_active
            await product.save()
            logging.info(f"Статус продукта {product_id} изменен на {is_active}")
            return True
        return False
    except Exception as e:
        logging.error(f"Ошибка при обновлении статуса продукта {product_id}: {e}")
        return False


async def delete_product(product_id: int) -> bool:
    """Удалить продукт из базы данных"""
    try:
        product = await Product.get_or_none(id=product_id)
        if product:
            await product.delete()
            logging.info(f"Продукт {product_id} удален")
            return True
        return False
    except Exception as e:
        logging.error(f"Ошибка при удалении продукта {product_id}: {e}")
        return False


async def get_products_paginated(page: int = 0, limit: int = 1) -> Tuple[List[Product], int, int]:
    """
    Получить продукты с пагинацией
    Возвращает: (продукты, общее_количество, текущая_страница)
    """
    try:
        total_count = await Product.all().count()
        products = await Product.all().order_by('id').offset(page * limit).limit(limit)
        return products, total_count, page
    except Exception as e:
        logging.error(f"Ошибка при получении продуктов с пагинацией: {e}")
        return [], 0, 0


def format_product_info(product: Product) -> str:
    """Форматировать информацию о продукте для отображения"""
    status_emoji = "✅" if product.is_active else "🚫"
    return (
        f"🆔 <b>ID:</b> {product.id}\n"
        f"📦 <b>Название:</b> {product.name}\n"
        f"💰 <b>Цена:</b> {product.price} uzs\n"
        f"{status_emoji} <b>Статус:</b> {'Активен' if product.is_active else 'Неактивен'}\n"
        f"📅 <b>Создан:</b> {product.created_at.strftime('%d.%m.%Y %H:%M')}"
    )
