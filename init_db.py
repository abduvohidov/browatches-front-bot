#!/usr/bin/env python3
"""
Скрипт для инициализации базы данных Tortoise ORM
Используется для создания таблиц и миграций
"""

import asyncio
import logging
from tortoise import Tortoise
from config import TORTOISE_ORM

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def init_database():
    """Инициализация базы данных"""
    try:
        logger.info("Инициализация базы данных...")
        
        # Инициализируем Tortoise ORM
        await Tortoise.init(config=TORTOISE_ORM)
        
        # Генерируем схемы таблиц
        await Tortoise.generate_schemas()
        
        logger.info("База данных успешно инициализирована!")
        logger.info("Таблицы созданы в файле db.sqlite3")
        
    except Exception as e:
        logger.error(f"Ошибка при инициализации базы данных: {e}")
        raise
    finally:
        # Закрываем соединения
        await Tortoise.close_connections()
        logger.info("Соединения с базой данных закрыты")


async def main():
    """Главная функция"""
    await init_database()


if __name__ == "__main__":
    asyncio.run(main())
