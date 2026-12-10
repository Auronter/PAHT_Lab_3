@echo off
chcp 65001 > nul
title Запуск веб-приложения: Простая перегонка

cd /d "%~dp0"

if not exist "venv" (
    echo [1/3] Создание виртуального окружения Python...
    python -m venv venv
)

echo [2/3] Проверка и установка зависимостей...
call venv\Scripts\activate.bat
pip install -r requirements.txt --quiet

echo [3/3] Запуск Streamlit...
streamlit run app.py

pause
