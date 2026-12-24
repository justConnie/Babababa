import csv
from .operations import create_table, validate_table


def load_table(filename, encoding="utf-8"):

    with open(filename, "r", newline="", encoding=encoding) as file:
        reader = csv.reader(file)

        try:
            headers = next(reader)
        except StopIteration:
            raise ValueError("CSV-файл пуст")

        if not headers:
            raise ValueError("CSV-файл не содержит заголовков")

        rows = list(reader)

    return create_table(headers, rows)


def save_table(table, filename, encoding="utf-8"):
    validate_table(table)

    with open(filename, "w", newline="", encoding=encoding) as file:
        writer = csv.writer(file)

        writer.writerow(table["headers"])
        writer.writerows(table["rows"])
