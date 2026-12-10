"""Сервис обмена семенами: консольное приложение (ПР3)."""

from datetime import date

import offers as offers_module
import seeds as seeds_module
import storage
from utils import input_int, input_text
from models import Seed, Offer, Exchange

MENU = """
=== Сервис обмена семенами ===
1. Показать семена
2. Найти семена по названию
3. Добавить семена
4. Создать предложение обмена
5. Показать открытые предложения
6. Проверить возможность обмена
7. Совершить обмен
8. Отменить предложение
9. Показать историю обменов
10. Статистика
0. Выход"""


def show_seeds(seeds: dict[int, Seed]) -> None:
    """Вывести список партий семян в виде таблицы."""
    if not seeds:
        print("Семян пока нет.")
        return
    print(f"{'№':<4}{'Владелец':<12}{'Культура':<12}{'Сорт':<24}"
          f"{'Кол-во':<8}{'Год':<6}")
    for seed in seeds.values():
        print(f"{seed.id:<4}{seed.owner:<12}{seed.crop:<12}"
              f"{seed.variety:<24}{seed.quantity:<8}"
              f"{seed.harvest_year:<6}")


def show_offers(offers: list[Offer], seeds: dict[int, Seed]) -> None:
    """Вывести открытые предложения обмена."""
    found = False
    for offer in offers_module.iter_open_offers(offers):
        seed = seeds[offer.seed_id]
        wanted = offer.wanted_crop or "любое"
        print(f"Предложение №{offer.id}: {seed.owner} отдаёт "
              f"{seed.crop} «{seed.variety}», {offer.quantity} шт. "
              f"(урожай {seed.harvest_year}). Хочет: {wanted}")
        found = True
    if not found:
        print("Открытых предложений нет.")


def show_exchanges(exchanges: list[Exchange]) -> None:
    """Вывести историю обменов."""
    if not exchanges:
        print("Обменов пока не было.")
        return
    for record in exchanges:
        print(f"Обмен №{record.id} по предложению №{record.offer_id}: "
              f"{record.requester} отдал {record.requested_quantity} "
              f"шт., получил {record.offered_quantity} шт. "
              f"(соотношение {record.ratio})")


def show_stats(
    seeds: dict[int, Seed], offers: list[Offer], exchanges: list[Exchange]
) -> None:
    """Вывести статистику по семенам, предложениям и обменам."""
    seed_stats = seeds_module.get_seed_stats(seeds)
    exchange_stats = offers_module.get_exchange_stats(offers, exchanges)
    print(f"Партий семян: {seed_stats['seed_count']}, "
          f"участников: {seed_stats['owner_count']}")
    print("Количество семян по культурам:")
    for crop, quantity in seed_stats["quantity_by_crop"].items():
        print(f"  {crop}: {quantity} шт.")
    print("Предложения по статусам:")
    for status, count in exchange_stats["offers_by_status"].items():
        print(f"  {status}: {count}")
    print(f"Совершено обменов: {exchange_stats['exchange_count']}")


def action_find_seeds(seeds: dict[int, Seed]) -> None:
    """Пункт меню: поиск семян по названию."""
    query = input_text("Часть названия культуры или сорта: ")
    found = seeds_module.find_seeds(seeds, query)
    if found:
        show_seeds({seed.id: seed for seed in found})
    else:
        print("Ничего не найдено.")


def action_add_seed(seeds: dict[int, Seed]) -> bool:
    """Пункт меню: добавление семян. Возвращает True, если данные
    изменились."""
    owner = input_text("Имя владельца: ")
    crop = input_text("Культура (например, Томат): ")
    variety = input_text("Сорт: ")
    quantity = input_int("Количество, шт.: ", min_value=1)
    year = input_int("Год урожая: ", min_value=1990)
    try:
        seed = seeds_module.add_seed(seeds, owner, crop, variety, quantity,
                                     year)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return False
    print(f"Партия №{seed.id} добавлена.")
    return True


def action_create_offer(
    offers: list[Offer], seeds: dict[int, Seed], current_year: int
) -> bool:
    """Пункт меню: создание предложения обмена."""
    show_seeds(seeds)
    seed_id = input_int("Номер партии семян: ")
    quantity = input_int("Сколько отдать, шт.: ", min_value=1)
    wanted = input("Какая культура нужна взамен (можно пусто): ")
    try:
        offer = offers_module.create_offer(offers, seeds, seed_id, quantity,
                                           wanted, current_year)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return False
    print(f"Предложение №{offer.id} создано.")
    return True


def action_check_exchange(
    offers: list[Offer], seeds: dict[int, Seed], current_year: int
) -> None:
    """Пункт меню: проверка возможности обмена (сценарий из ПР1)."""
    offer_id = input_int("Номер предложения: ")
    offer = offers_module.find_offer(offers, offer_id)
    if offer is None:
        print("Предложение не найдено.")
        return
    seed_id = input_int("Номер вашей партии семян: ")
    quantity = input_int("Сколько отдадите, шт.: ", min_value=1)
    if seed_id not in seeds:
        print("Партия семян не найдена.")
        return
    print(offers_module.check_exchange_status(
        seeds, offer, seed_id, quantity, current_year))


def action_perform_exchange(
    seeds: dict[int, Seed],
    offers: list[Offer],
    exchanges: list[Exchange],
    current_year: int,
) -> bool:
    """Пункт меню: совершение обмена."""
    offer_id = input_int("Номер предложения: ")
    requester = input_text("Ваше имя: ")
    seed_id = input_int("Номер вашей партии семян: ")
    quantity = input_int("Сколько отдадите, шт.: ", min_value=1)
    try:
        record = offers_module.perform_exchange(
            seeds, offers, exchanges, offer_id, requester, seed_id,
            quantity, current_year)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return False
    print(f"Обмен №{record.id} совершён. {record.status}")
    return True


def action_cancel_offer(offers: list[Offer]) -> bool:
    """Пункт меню: отмена предложения."""
    offer_id = input_int("Номер предложения для отмены: ")
    try:
        offers_module.cancel_offer(offers, offer_id)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return False
    print("Предложение отменено.")
    return True


def save_all(
    seeds: dict[int, Seed], offers: list[Offer], exchanges: list[Exchange]
) -> None:
    """Сохранить все данные приложения в JSON-файлы."""
    storage.save_seeds(seeds)
    storage.save_offers(offers)
    storage.save_exchanges(exchanges)


def main() -> None:
    """Точка запуска: загрузка данных и цикл меню."""
    try:
        seeds = storage.load_seeds()
        offers = storage.load_offers(seeds=seeds)
        exchanges = storage.load_exchanges(offers=offers, seeds=seeds)
    except ValueError as error:
        print(f"Не удалось загрузить данные: {error}")
        return

    current_year = date.today().year
    while True:
        print(MENU)
        try:
            choice = input_int("Выберите действие: ", min_value=0)
        except (EOFError, KeyboardInterrupt):
            print("\nЗавершение работы.")
            break
        changed = False
        if choice == 0:
            print("До свидания!")
            break
        elif choice == 1:
            show_seeds(seeds)
        elif choice == 2:
            action_find_seeds(seeds)
        elif choice == 3:
            changed = action_add_seed(seeds)
        elif choice == 4:
            changed = action_create_offer(offers, seeds, current_year)
        elif choice == 5:
            show_offers(offers, seeds)
        elif choice == 6:
            action_check_exchange(offers, seeds, current_year)
        elif choice == 7:
            changed = action_perform_exchange(seeds, offers, exchanges,
                                              current_year)
        elif choice == 8:
            changed = action_cancel_offer(offers)
        elif choice == 9:
            show_exchanges(exchanges)
        elif choice == 10:
            show_stats(seeds, offers, exchanges)
        else:
            print("Такого пункта нет в меню.")
        if changed:
            save_all(seeds, offers, exchanges)


if __name__ == "__main__":
    main()
