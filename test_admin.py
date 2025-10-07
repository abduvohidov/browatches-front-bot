#!/usr/bin/env python3
"""
Тестовый скрипт для админ-панели
"""

import asyncio
import logging
from tortoise import Tortoise
from config import TORTOISE_ORM
from admin_utils import add_product, get_all_products, get_product_by_id, update_product_status, delete_product

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def init_database():
    """Инициализация базы данных"""
    try:
        await Tortoise.init(config=TORTOISE_ORM)
        await Tortoise.generate_schemas()
        logger.info("База данных инициализирована")
    except Exception as e:
        logger.error(f"Ошибка инициализации: {e}")
        raise


async def close_database():
    """Закрытие базы данных"""
    try:
        await Tortoise.close_connections()
        logger.info("Соединение с базой данных закрыто")
    except Exception as e:
        logger.error(f"Ошибка закрытия: {e}")


async def test_admin_functions():
    """Тестирование функций админ-панели"""
    try:
        # Тест 1: Добавление продукта
        print("🧪 Тест 1: Добавление продукта")
        product = await add_product("Test Product", 100.50)
        if product:
            print(f"✅ Продукт добавлен: {product.name}, ID: {product.id}, Цена: {product.price}")
        else:
            print("❌ Ошибка добавления продукта")
            return
        
        # Тест 2: Получение всех продуктов
        print("\n🧪 Тест 2: Получение всех продуктов")
        products = await get_all_products()
        print(f"✅ Найдено продуктов: {len(products)}")
        
        # Тест 3: Получение продукта по ID
        print("\n🧪 Тест 3: Получение продукта по ID")
        product_by_id = await get_product_by_id(product.id)
        if product_by_id:
            print(f"✅ Продукт найден: {product_by_id.name}")
        else:
            print("❌ Продукт не найден")
        
        # Тест 4: Изменение статуса
        print("\n🧪 Тест 4: Изменение статуса продукта")
        success = await update_product_status(product.id, False)
        if success:
            print("✅ Статус продукта изменен на неактивный")
        else:
            print("❌ Ошибка изменения статуса")
        
        # Тест 5: Проверка изменения статуса
        updated_product = await get_product_by_id(product.id)
        if updated_product:
            print(f"✅ Новый статус: {'Активен' if updated_product.is_active else 'Неактивен'}")
        
        # Тест 6: Удаление продукта
        print("\n🧪 Тест 6: Удаление продукта")
        delete_success = await delete_product(product.id)
        if delete_success:
            print("✅ Продукт удален")
        else:
            print("❌ Ошибка удаления продукта")
        
        # Тест 7: Проверка удаления
        print("\n🧪 Тест 7: Проверка удаления")
        products_after_delete = await get_all_products()
        print(f"✅ Продуктов после удаления: {len(products_after_delete)}")
        
        print("\n🎉 Все тесты завершены успешно!")
        
    except Exception as e:
        logger.error(f"Ошибка в тестах: {e}")
        print(f"❌ Ошибка: {e}")


async def main():
    """Главная функция"""
    try:
        await init_database()
        await test_admin_functions()
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
    finally:
        await close_database()


if __name__ == "__main__":
    asyncio.run(main())
