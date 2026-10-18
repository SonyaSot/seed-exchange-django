# Сервис обмена семенами — ПР6 (Django-шаблоны)

Развитие индивидуального сквозного проекта ПР1–ПР5. Сохранены консольное приложение `main.py`, классы `Seed`, `Offer`, `Exchange`, JSON-хранилище и тесты.

## Запуск на Windows / VS Code (PowerShell)

```powershell
py -m venv pr6
.\pr6\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ . Основные маршруты: `/`, `/seeds/`, `/seeds/1/`, `/offers/`, `/offers/1/`, `/exchanges/`, `/exchanges/1/`. Числовые ID должны существовать в JSON. Для отсутствующих объектов сервер возвращает 404.

## Архитектура ПР6

- `seed_exchange_web/`: настройки и корневые маршруты Django.
- `homepage/`: главная страница и обработчик 404.
- `seed_catalog/`: каталог партий и карточки семян.
- `trade_offers/`: предложения обмена.
- `exchange_history/`: история проведённых обменов.
- `templates/base.html`: общий макет HTML, Bootstrap, CSS, JS и подвал.
- `templates/includes/navigation.html`: общая навигация через `{% url %}`.
- `*/templates/*/`: дочерние шаблоны с `{% extends %}`, `{% block %}`, `{% for %}`, `{% empty %}`, `{% if %}`, фильтрами и включаемыми карточками `{% include %}`.
- `homepage/static/homepage/`: собственные CSS и JavaScript.
- `web_data.py`, `storage.py`, `data/*.json`: источник данных, как в ПР3/ПР5. Django ORM не используется.

Все views вызывают `render(request, template, context)`: HTML-строки и функция `page()` из ПР5 удалены. Ссылки используют именованные URL-пространства `homepage`, `seed_catalog`, `trade_offers`, `exchange_history`.

## Проверка

```powershell
python -m pytest -v
python -m flake8 .
python manage.py check
python manage.py findstatic homepage/css/style.css
```

При необходимости проверяйте страницы в браузере, включая ошибку 404 при открытии несуществующего ID. Для сохранения работы в исходном Git-репозитории используйте `git add .` и `git commit -m "PR6: Django templates and static files"`. В переданном архиве история Git не включена.
