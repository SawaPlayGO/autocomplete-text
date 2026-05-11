# Autocomplete API

Веб-сервис для предсказания следующего слова на основе цепей Маркова, построенный на FastAPI.

## Описание

Приложение использует модель цепей Маркова для предсказания следующего слова в последовательности. Модель обучается на текстовом корпусе и может работать как с токенизацией по словам, так и по символам.

## Структура проекта

```
autocomplete-text/
├── app.py                      # Основное приложение FastAPI
├── main.py                     # Скрипт для локального тестирования
├── Dockerfile                  # Docker конфигурация
├── pytest.ini                  # Конфигурация pytest
├── pyproject.toml              # Конфигурация проекта
├── README.md                   # Документация
├── src/
│   ├── __init__.py
│   ├── config.py               # Конфигурация приложения
│   ├── api/                    # API маршруты
│   │   ├── __init__.py
│   │   └── routes.py           # Эндпоинты
│   ├── services/               # Бизнес-логика
│   │   ├── __init__.py
│   │   └── predictor.py        # Сервис предсказания
│   ├── schemas/                # Pydantic модели
│   │   ├── __init__.py
│   │   └── prediction.py       # Схемы запросов/ответов
│   ├── models/                 # ML модели
│   │   ├── __init__.py
│   │   ├── base.py             # Базовый класс
│   │   └── markov_chain.py     # Реализация цепей Маркова
│   ├── types/                  # Типы и enum
│   │   └── enums.py
│   └── data/
│       └── war_and_peace.ru.txt # Данные для обучения
└── tests/                      # Unit тесты
    ├── __init__.py
    ├── test_api.py             # Тесты API
    └── test_markov_chain.py    # Тесты модели
```

## Установка

### Требования
- Python 3.12+
- uv (для управления зависимостями)

### Установка uv

**Linux/Mac:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Или через pip:**
```bash
pip install uv
```

### Локальная установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd autocomplete-text
```

2. Установите зависимости:
```bash
uv pip install -e .
```

3. Для разработки установите dev зависимости:
```bash
uv pip install -e ".[dev]"
```

### Docker установка

1. Соберите образ:
```bash
docker build -t autocomplete-api .
```

2. Запустите контейнер:
```bash
docker run -p 8000:8000 autocomplete-api
```

## Использование

### Запуск локально

```bash
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Приложение будет доступно по адресу `http://localhost:8000`

### Запуск в Docker

```bash
docker run -p 8000:8000 autocomplete-api
```

## API Документация

### Эндпоинты

#### 1. Получить информацию о приложении
```
GET /
```

**Ответ:**
```json
{
  "message": "Autocomplete API",
  "version": "1.0.0",
  "description": "API для предсказания следующего слова на основе цепей Маркова",
  "endpoints": {
    "predict": "/api/predict (POST)",
    "health": "/api/health (GET)"
  }
}
```

#### 2. Предсказать следующее слово
```
POST /api/predict
```

**Запрос:**
```json
{
  "context": "Ты был для меня как"
}
```

**Ответ:**
```json
{
  "context": "Ты был для меня как",
  "next_word": "звезда"
}
```

#### 3. Проверить здоровье приложения
```
GET /api/health
```

**Ответ:**
```json
{
  "status": "healthy",
  "service": "autocomplete-api"
}
```

### Интерактивная документация

После запуска приложения откройте в браузере:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Разработка

### Подготовка окружения

1. Установите dev зависимости:
```bash
uv pip install -e ".[dev]"
```

2. Убедитесь, что инструменты установлены:
```bash
uv run pytest --version
uv run black --version
uv run mypy --version
```

### Запуск приложения локально

```bash
uv run uvicorn app:app --reload
```

Или через Python:
```bash
uv run python -m uvicorn app:app --reload
```

### Запуск приложения через Docker

С использованием docker-compose:
```bash
docker-compose up --build
```

Или вручную:
```bash
docker build -t autocomplete-api .
docker run -p 8000:8000 autocomplete-api
```

### Запуск всех тестов

```bash
uv run pytest
```

### Запуск с подробным выводом

```bash
uv run pytest -v
```

### Запуск с покрытием кода

```bash
uv run pytest --cov=src --cov-report=html
```

### Запуск конкретного тестового файла

```bash
uv run pytest tests/test_markov_chain.py
uv run pytest tests/test_api.py
```

### Запуск конкретного теста

```bash
uv run pytest tests/test_markov_chain.py::TestMarkovChainAutocomplete::test_model_initialization
```

## Решение проблем

### Проблема: Модели не загружаются

1. Убедитесь, что путь к данным правильный
2. Проверьте, что файл данных существует
3. Проверьте права доступа к файлу

### Проблема: Тесты падают

1. Убедитесь, что все зависимости установлены через `uv pip install -e ".[dev]"`
2. Проверьте, что окружение активировано
3. Запустите `uv run pytest -v` для подробного вывода

### Проблема: Docker не работает

1. Убедитесь, что Docker установлен и запущен
2. Проверьте логи: `docker-compose logs api`
3. Пересоберите образ: `docker-compose up --build`

### Проблема: uv не найден

Переустановите uv:
```bash
pip install --upgrade uv
```

## Конфигурация

Основные параметры находятся в `src/config.py`:

```python
DATA_PATH = "src/data/war_and_peace.ru.txt"  # Путь к данным
MODEL_ORDER = 2                               # Порядок цепи Маркова
MODEL_TOKEN_TYPE = "WORD"                     # Тип токенизации
```

### Параметры модели

- **MODEL_ORDER**: Количество предыдущих токенов для предсказания
  - Чем выше значение, тем точнее, но специфичнее предсказания
  - Диапазон: 1-5 (рекомендуется)

- **MODEL_TOKEN_TYPE**: Тип токенизации
  - `WORD` - разделение по словам
  - `SYMBOL` - разделение по символам

## Архитектура

### Слои приложения

1. **API Layer** (`src/api/`) 
   - Определение REST эндпоинтов
   - Валидация входных данных

2. **Services Layer** (`src/services/`)
   - Бизнес-логика приложения
   - Управление жизненным циклом модели

3. **Models Layer** (`src/models/`)
   - Реализация алгоритмов ML
   - Базовые классы и интерфейсы

4. **Schemas Layer** (`src/schemas/`)
   - Pydantic модели для валидации

## Жизненный цикл приложения

1. **Startup** (`lifespan`)
   - Загрузка конфигурации
   - Инициализация модели
   - Загрузка и обучение модели на данных
   - Вывод статус-сообщения

2. **Request Handling**
   - Валидация запроса через Pydantic
   - Обработка в соответствующем эндпоинте
   - Возврат результата

3. **Shutdown** (`lifespan`)
   - Очистка ресурсов
   - Вывод статус-сообщения

## Примеры использования

### cURL

```bash
# Предсказание следующего слова
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"context":"Война и"}'

# Проверка здоровья
curl http://localhost:8000/api/health
```

### Python (requests)

```python
import requests

url = "http://localhost:8000/api/predict"
payload = {"context": "Война и"}
response = requests.post(url, json=payload)
print(response.json())
```

### JavaScript (fetch)

```javascript
fetch('http://localhost:8000/api/predict', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({context: 'Война и'})
})
.then(r => r.json())
.then(data => console.log(data))
```