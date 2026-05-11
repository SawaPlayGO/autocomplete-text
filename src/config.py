import os
from pathlib import Path

# Корневая папка проекта
BASE_DIR = Path(__file__).parent.parent

# Пути к данным
DATA_PATH = os.path.join(BASE_DIR, "src", "data", "war_and_peace.ru.txt")

# Параметры модели
MODEL_ORDER = 2
MODEL_TOKEN_TYPE = "WORD"  # WORD или SYMBOL

# Параметры API
API_TITLE = "Autocomplete API"
API_DESCRIPTION = "API для предсказания следующего слова на основе цепей Маркова"
API_VERSION = "1.0.0"
