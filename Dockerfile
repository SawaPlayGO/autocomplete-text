FROM python:3.12-slim

WORKDIR /app

# Установим uv
RUN pip install --no-cache-dir uv

# Копируем файлы проекта
COPY pyproject.toml README.md ./

# Устанавливаем зависимости
RUN uv pip install --no-cache-dir --system -e .

# Копируем приложение
COPY . .

# Expose порт
EXPOSE 8000

# Команда запуска
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
