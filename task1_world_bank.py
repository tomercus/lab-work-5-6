"""
Laboratory Work 5-6, Variant 9
Отримання даних про чисельність населення Азербайджану з API Світового банку.
Показник: SP.POP.TOTL — Population, total.
"""

import csv
import json
from pathlib import Path
from urllib.request import Request, urlopen

COUNTRY_CODE = "AZE"
INDICATOR_CODE = "SP.POP.TOTL"
API_URL = (
    f"https://api.worldbank.org/v2/country/{COUNTRY_CODE}/indicator/"
    f"{INDICATOR_CODE}?format=json&per_page=100"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
JSON_PATH = DATA_DIR / "azerbaijan_population.json"
CSV_PATH = DATA_DIR / "azerbaijan_population.csv"


def download_json(url: str):
    """Надсилає HTTP GET-запит і повертає отриману відповідь у форматі JSON."""
    request = Request(url, headers={"User-Agent": "Python-Lab-Student/1.0"})
    with urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Помилка HTTP: {response.status}")
        return json.loads(response.read().decode("utf-8"))


def save_json(data, path: Path):
    """Зберігає необроблену відповідь API у файл JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def convert_to_csv(api_data, path: Path):
    """Перетворює записи Світового банку на табличний CSV-файл."""
    if not isinstance(api_data, list) or len(api_data) < 2 or not api_data[1]:
        raise ValueError("API не повернуло записів для перетворення.")

    records = api_data[1]
    fields = ["country", "country_code", "indicator", "indicator_code", "year", "value"]

    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for item in records:
            writer.writerow({
                "country": item.get("country", {}).get("value", ""),
                "country_code": item.get("countryiso3code", ""),
                "indicator": item.get("indicator", {}).get("value", ""),
                "indicator_code": item.get("indicator", {}).get("id", ""),
                "year": item.get("date", ""),
                "value": item.get("value", "")
            })


def display_file(path: Path):
    """Виводить вміст створеного файла на екран."""
    print(f"\n===== ВМІСТ ФАЙЛУ {path.name} =====")
    print(path.read_text(encoding="utf-8-sig"))


def main():
    print("Завантаження даних із API Світового банку...")
    print(f"URL: {API_URL}")
    api_data = download_json(API_URL)

    save_json(api_data, JSON_PATH)
    convert_to_csv(api_data, CSV_PATH)

    print(f"\nJSON збережено: {JSON_PATH}")
    print(f"CSV збережено: {CSV_PATH}")
    display_file(JSON_PATH)
    display_file(CSV_PATH)
    print("\nОбробку даних успішно завершено.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Під час виконання сталася помилка: {error}")
        raise
