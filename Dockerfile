# Dockerfile
# Используем официальный образ Python
FROM python:3.11-slim

# Установка переменных окружения
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Установка рабочей директории
WORKDIR /app

# Установка зависимостей (нужны для psycopg2)
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc

# Копирование файла требований и установка зависимостей
COPY requirements.txt /app/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Копирование всего остального кода
COPY . /app/