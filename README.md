# Практическая работа №5 — сервис обмена семенами (Django)

Сквозной проект ПР1–ПР3 продолжен в ПР5. Исходная консольная версия
и три класса `Seed`, `Offer`, `Exchange` сохранены без замены на Django ORM.

## Запуск в PowerShell (из папки проекта)

```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ в браузере. Остановить сервер — Ctrl+C.

## Страницы и маршруты

| URL | Назначение |
|---|---|
| `/` | главная страница и навигация |
| `/seeds/` | список партий семян |
| `/seeds/<int:seed_id>/` | конкретная партия семян |
| `/offers/` | все предложения обмена |
| `/offers/<int:offer_id>/` | отдельное предложение |
| `/exchanges/` | история обменов |
| `/exchanges/<int:exchange_id>/` | отдельная запись истории |
| неизвестный URL | собственная страница 404 |

## Организация проекта

- `seed_exchange_web/`: Django-конфигурация и корневые URL.
- `homepage/`: главная страница, общий каркас `page()` и ошибка 404.
- `seed_catalog/`: список партий семян и детали партии.
- `trade_offers/`: предложения обменов и их детали.
- `exchange_history/`: история обменов и детали записи.
- `web_data.py`: чтение JSON посредством существующего `storage.py`.
- `models.py`: классы ПР3 `Seed`, `Offer`, `Exchange`.
- `seeds.py`, `offers.py`, `storage.py`, `main.py`: код ПР3.
- `tests/`: тесты объектной модели и Django-маршрутов.

## Данные

Существующие данные размещаются в каталоге `data/`: `seeds.json`,
`offers.json`, `exchanges.json`. В архив включены учебные примеры семян, предложений и обмена.
Если файлов нет, страницы отобразят пустые списки. Добавлять данные можно через прежнее консольное меню:

```powershell
python main.py
```

После изменения данных достаточно обновить страницы в браузере.
JSON не преобразуется в Django ORM. Сайт на этом этапе только читает данные;
веб-формы и редактирование появятся в следующих практических работах.

## Тестирование и качество

```powershell
python -m pytest -v
python -m flake8 .
python manage.py check
```

## Git (в существующем репозитории)

```powershell
git status
git add .
git commit -m "PR5: add Django pages for seed exchange"
git push
```

В методичке требуется префикс `PR5:`. Коммит выполняется пользователем
в своём репозитории; в исходном ZIP каталога `.git` не было.

## Что реализовано в ПР5

HTTP GET, раздельные URLconf, view-функции, `HttpResponse`,
динамические маршруты с целочисленными ID, навигация, HTML, CSS,
Bootstrap 5.3 CDN, 404, отображение объектов из JSON.
Django ORM, Forms, авторизация и запись из веб-интерфейса не требуются.
