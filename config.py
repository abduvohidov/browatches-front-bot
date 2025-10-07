import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = "8411883721:AAEinMPpYwWWKoDDsT1dBbs2Uuao3xA7HS0"
ADMIN_CHAT_ID = 1247573660
GOOGLE_SHEETS_URL = "https://docs.google.com/spreadsheets/d/1QmBN04iLm4NlxXeKzWxe7QLCglmP9RtUM_eMVc2b8uY/edit?usp=sharing"

# Настройки веб-сервера
WEB_SERVER_PORT = 3000

# Настройки ORM (Tortoise)
# Используем SQLite файл в корне проекта: db.sqlite3
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQLITE_DB_PATH = os.path.join(BASE_DIR, "db.sqlite3")

TORTOISE_ORM = {
    "connections": {
        "default": f"sqlite://{SQLITE_DB_PATH}"
    },
    "apps": {
        "models": {
            # Путь до модуля с моделями
            "models": ["models", "models"],
            "default_connection": "default",
        },
    },
}
