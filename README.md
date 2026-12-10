# ПР15 — Автоматизированное тестирование сервиса обмена семенами

Продолжение ПР14. Функции сайта и права доступа сохранены. Добавлены тесты в папке `tests/`:
`conftest.py` — фикстуры пользователей, партий семян и предложений;
`test_pr15_models.py` — связи ORM, целостность данных;
`test_pr15_forms.py` — правильный и ошибочный ввод;
`test_pr15_web.py` — URL, CBV, фильтры, права доступа и комментарии;
`test_pr15_accounts.py` — регистрация, вход, выход, профиль, сброс пароля.

## Запуск на Windows
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py import_seed_data
.\.venv\Scripts\python.exe manage.py runserver
```
Или `ЗАПУСК_ПЕРВЫЙ_РАЗ.bat`.

## Проверка (сервер останавливается Ctrl+C)
```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m pytest -q tests/test_pr15_web.py
.\.venv\Scripts\python.exe -m pytest --lf
```
Pytest-django создаёт отдельную тестовую базу; личные записи основной базы не меняются.
