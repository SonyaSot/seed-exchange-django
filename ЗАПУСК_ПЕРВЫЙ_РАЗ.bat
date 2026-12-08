@echo off
 chcp 65001 >nul
 cd /d "%~dp0"
 if not exist .venv\Scripts\python.exe (py -3 -m venv .venv)
 if not exist .venv\Scripts\python.exe (echo Python не найден & pause & exit /b 1)
 .venv\Scripts\python.exe -m pip install -r requirements.txt
 if errorlevel 1 (echo Не удалось установить зависимости & pause & exit /b 1)
 .venv\Scripts\python.exe manage.py migrate
 if errorlevel 1 (echo Ошибка миграций & pause & exit /b 1)
 .venv\Scripts\python.exe manage.py import_seed_data
 .venv\Scripts\python.exe manage.py check
 .venv\Scripts\python.exe manage.py runserver
 pause
