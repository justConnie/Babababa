from .operations import validate_table, print_table
from contextlib import redirect_stdout


def save_table(table, filename, encoding="utf-8"):
    validate_table(table)

    with open(filename, "w", encoding=encoding) as file:
        with redirect_stdout(file):
            print_table(table)
