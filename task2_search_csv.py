"""
Laboratory Work 5-6, Variant 9
Пошук записів у CSV-файлі, створеному в Task 1.
"""

import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "azerbaijan_population.csv"


def search_csv(file_path: Path, query: str):
    """Шукає збіги за роком, значенням або назвою країни."""
    results = []
    query = query.strip().casefold()

    with file_path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            searchable_text = " ".join([
                row.get("country", ""),
                row.get("year", ""),
                row.get("value", ""),
                row.get("indicator", "")
            ]).casefold()

            if query in searchable_text:
                results.append(row)

    return results


def main():
    if not CSV_PATH.exists():
        print("CSV-файл не знайдено. Спочатку запустіть task1_world_bank.py.")
        return

    print("ПОШУК ДАНИХ ПРО НАСЕЛЕННЯ АЗЕРБАЙДЖАНУ")
    query = input("Введіть рік, частину значення або назву країни: ")
    results = search_csv(CSV_PATH, query)

    if results:
        print(f"\nЗнайдено записів: {len(results)}")
        for number, row in enumerate(results, start=1):
            print(
                f"{number}. Країна: {row['country']}; "
                f"рік: {row['year']}; населення: {row['value']}"
            )
    else:
        print("За вашим запитом нічого не знайдено.")


if __name__ == "__main__":
    main()
