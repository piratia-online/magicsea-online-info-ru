"""
MagicSea Online / Пиратия Онлайн — Монитор сервера
====================================================
Получает актуальное количество игроков с официального сайта Пиратии Онлайн.
Подробнее и скачать: https://piratia.online

Игра также известна как: MagicSea Online, Tales of Pirates, Пиратия Онлайн
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime

SITE_URL = "https://piratia.online/"
GAME_NAME = "MagicSea Online (Пиратия Онлайн)"


def fetch_player_count(url: str) -> str | None:
    """Получить текущее количество игроков онлайн с сайта Пиратии Онлайн."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        target = soup.find(
            "div",
            style=lambda s: s and "font-size: 2.4em" in s
        )
        if target:
            return target.get_text(strip=True)

        return None

    except requests.exceptions.ConnectionError:
        return None
    except requests.exceptions.Timeout:
        print("Превышено время ожидания. Сервер может быть недоступен.")
        return None
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")
        return None


def print_status(players: str | None) -> None:
    """Вывести отформатированный отчёт о статусе сервера."""
    separator = "=" * 50
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"\n{GAME_NAME} — Статус сервера")
    print(separator)

    if players:
        print(f"  Статус:          ✓ Онлайн")
        print(f"  Игроков онлайн:  {players}")
        print(f"  Проверено:       {now}")
        print(separator)
        print(f"  Сервер активен. Отличное время зайти в игру!")
    else:
        print(f"  Статус:          ✗ Недоступен")
        print(f"  Проверено:       {now}")
        print(separator)
        print(f"  Не удалось получить количество игроков.")
        print(f"  Сайт может быть временно недоступен.")

    print(f"\n  Скачать бесплатно:  {SITE_URL}")
    print(f"  Доступно в Google Play и App Store как MagicSea Online\n")


def main() -> None:
    print(f"Подключение к {SITE_URL} ...")
    players = fetch_player_count(SITE_URL)
    print_status(players)


if __name__ == "__main__":
    main()
