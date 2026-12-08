# ПР13 — Классовые представления Django (CBV)

Сквозной проект «Сервис обмена семенами». Основные модели Seed, Offer, Exchange сохранены.
Каталог и карточка партии переведены на ListView/DetailView; создание и редактирование на CreateView/UpdateView.
DataMixin добавляет заголовок и настройки пагинации. Фильтры и сортировка сохраняются при переходе между страницами.
Исправлены старые ошибки: ImageField для формы загрузки и конфликт имён агрегатных функций в статистике.

## Запуск на Windows
1. Откройте эту папку в VS Code (она содержит manage.py).
2. Запустите `ЗАПУСК_ПЕРВЫЙ_РАЗ.bat` либо по очереди:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py import_seed_data
.\.venv\Scripts\python.exe manage.py runserver
```
3. Откройте http://127.0.0.1:8000/seeds/.
4. Для проверки: `.\.venv\Scripts\python.exe manage.py check` и `.\.venv\Scripts\python.exe -m pytest -v`.
Важно: каждая практическая работа использует отдельный файл db.sqlite3 и отдельное виртуальное окружение.
