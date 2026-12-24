def create_table(headers, rows=None):
    if not isinstance(headers, (list, tuple)):
        raise TypeError("Заголовки должны быть списком или кортежем")

    if not headers:
        raise ValueError("Таблица должна содержать хотя бы один столбец")

    if not all(isinstance(h, str) for h in headers):
        raise TypeError("Названия столбцов должны быть строками")

    if len(set(headers)) != len(headers):
        raise ValueError("Названия столбцов не должны повторяться")

    if rows is None:
        rows = []

    if not isinstance(rows, (tuple, list)):
        raise TypeError("Строки должны быть списком или кортежем")

    rws = []

    for row in rows:
        if not isinstance(row, (list, tuple)):
            raise TypeError("Каждая строка должна быть списком или кортежем")

        if len(row) != len(headers):
            raise ValueError("Количество значений не совпадает с количеством столбцов")

        rws.append(
            row if isinstance(row, list) else list(row)
        )

    return {
        "headers": list(headers),
        "rows": rws,
    }


def validate_table(table):
    if not isinstance(table, dict):
        raise TypeError("Таблица должна быть словарем")

    required_keys = {"headers", "rows"}

    headers = table["headers"]
    rows = table["rows"]

    if not isinstance(headers, list) or not headers:
        raise ValueError("Некорректные заголовки таблицы")

    if not isinstance(rows, list):
        raise TypeError("Строки таблицы должны быть списком")

    if len(set(headers)) != len(headers):
        raise ValueError("Названия столбцов не должны повторяться")

    for row in rows:
        if not isinstance(row, list):
            raise TypeError("Каждая строка должна быть списком")

        if len(row) != len(headers):
            raise ValueError("Некорректное количество значений в строке")

    return True


def get_column_index(table, column):
    validate_table(table)

    if isinstance(column, int) and not isinstance(column, bool):
        if 0 <= column < len(table["headers"]):
            return column

        raise IndexError("Номер столбца вне диапазона")

    if isinstance(column, str):
        if column in table["headers"]:
            return table["headers"].index(column)

        raise KeyError(f"Столбец '{column}' не найден")

    raise TypeError("Столбец задается индексом или названием")


def infer_type(values):
    values = [value for value in values if value is not None]

    if not values:
        return str

    # Если значения уже имеют типы Python, сохраняем их семантику.
    if all(isinstance(value, bool) for value in values):
        return bool

    if all(isinstance(value, int) and not isinstance(value, bool) for value in values):
        return int

    if all(isinstance(value, (int, float)) and not isinstance(value, bool) for value in values):
        return float

    if all(isinstance(value, str) for value in values):
        normalized = [value.strip().lower() for value in values]

        if all(value in ("true", "false", "да", "нет", "yes", "no") for value in normalized):
            return bool

        try:
            for value in values:
                int(value)
            return int
        except ValueError:
            pass

        try:
            for value in values:
                float(value.replace(",", "."))
            return float
        except ValueError:
            pass

    return str


def convert_value(value, dtype):
    if value is None:
        return None

    if dtype is bool:
        if isinstance(value, bool):
            return value

        if isinstance(value, str):
            value = value.strip().lower()

            if value in ("true", "1", "да", "yes"):
                return True

            if value in ("false", "0", "нет", "no"):
                return False

            raise ValueError("Невозможно преобразовать значение в bool")

        if value in (0, 1):
            return bool(value)

        raise ValueError("Невозможно преобразовать значение в bool")

    if dtype is float and isinstance(value, str):
        value = value.replace(",", ".")

    return dtype(value)


def get_rows_by_number(table, start, stop=None, copy_table=False):
    validate_table(table)

    if not isinstance(start, int) or isinstance(start, bool):
        raise TypeError("start должен быть целым числом")

    if not isinstance(copy_table, bool):
        raise TypeError("copy_table должен быть bool")

    rows = table["rows"]

    if start < 0 or start >= len(rows):
        raise IndexError("Начальная строка вне диапазона")

    if stop is None:
        selected = [rows[start]]

    else:
        if not isinstance(stop, int) or isinstance(stop, bool):
            raise TypeError("stop должен быть целым числом")

        if stop < start or stop > len(rows):
            raise IndexError("Некорректная конечная строка")

        selected = rows[start:stop]

    if copy_table:
        selected = [row.copy() for row in selected]

    return {
        "headers": table["headers"],
        "rows": selected,
    }


def get_rows_by_index(table, *args):
    validate_table(table)

    if not args:
        raise ValueError("Необходимо передать хотя бы одно значение")

    selected = [
        row for row in table["rows"]
        if row[0] in args
    ]

    return {
        "headers": table["headers"],
        "rows": selected,
    }

def get_values(table, column=0):
    index = get_column_index(table, column)
    values = [row[index] for row in table["rows"]]
    dtype = infer_type(values)

    return [convert_value(value, dtype) for value in values]


def get_value(table, column=0):
    validate_table(table)

    if len(table["rows"]) != 1:
        raise ValueError("Таблица должна содержать ровно одну строку")

    return get_values(table, column)[0]


def set_values(table, values, column=0):
    validate_table(table)

    index = get_column_index(table, column)

    if not isinstance(values, (list, tuple)):
        raise TypeError("values должен быть списком или кортежем")

    if len(values) != len(table["rows"]):
        raise ValueError("Количество значений не совпадает с количеством строк")

    current_values = [row[index] for row in table["rows"]]
    dtype = infer_type(current_values) if current_values else infer_type(values)

    converted = [
        convert_value(value, dtype)
        for value in values
    ]

    for row, value in zip(table["rows"], converted):
        row[index] = value


def set_value(table, value, column=0):
    validate_table(table)

    if len(table["rows"]) != 1:
        raise ValueError("Таблица должна содержать ровно одну строку")

    set_values(table, [value], column)


def print_table(table):
    validate_table(table)

    headers = table["headers"]
    rows = table["rows"]

    widths = [
        max(
            [len(str(headers[i]))] +
            [len(str(row[i])) for row in rows]
        )
        for i in range(len(headers))
    ]

    separator = "+".join("-" * (width + 2) for width in widths)

    print(separator)

    print(
        "|".join(
            f" {headers[i]:<{widths[i]}} "
            for i in range(len(headers))
        )
    )

    print(separator)

    for row in rows:
        print(
            "|".join(
                f" {str(row[i]):<{widths[i]}} "
                for i in range(len(headers))
            )
        )

    print(separator)



