import pickle
from .operations import validate_table


def load_table(filename):
    with open(filename, "rb") as file:
        table = pickle.load(file)

    validate_table(table)

    return table


def save_table(table, filename):
    validate_table(table)

    with open(filename, "wb") as file:
        pickle.dump(
            table,
            file
        )
