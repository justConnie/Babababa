from table_package.operations import *
from table_package import csv_module
from table_package import pickle_module
from table_package import text_module


headers = ["ID", "Имя", "Возраст", "Средний балл"]

rows = [
    [1, "Иван", 19, 4.5],
    [2, "Мария", 20, 4.8],
    [3, "Петр", 18, 3.9],
    [4, "Анна", 21, 4.7]
]

table = create_table(headers, rows)

print("ИСХОДНАЯ ТАБЛИЦА")
print_table(table)


print("\nПЕРВЫЕ ДВЕ СТРОКИ")

part = get_rows_by_number(table, 0, 2)
print_table(part)

print("\nСТРОКА С ID = 2")

student = get_rows_by_index(table, 2)
print_table(student)


print("\nИМЕНА СТУДЕНТОВ")

print(get_values(table, "Имя"))


print("\nИМЯ СТУДЕНТА С ID = 2")

print(get_value(student, "Имя"))


set_value(student, "Михаил", "Имя")

print("\nТАБЛИЦА ПОСЛЕ ИЗМЕНЕНИЯ")

print_table(table)


set_values(table, [20, 21, 19, 22], "Возраст")

print("\nПОСЛЕ ИЗМЕНЕНИЯ ВОЗРАСТА")

print_table(table)

print("\nИСХОДНАЯ ТАБЛИЦА")
print_table(table)


csv_module.save_table(table, "students.csv")

csv_table = csv_module.load_table("students.csv")


print("\nТАБЛИЦА ИЗ CSV")
print_table(csv_table)


pickle_module.save_table(table, "students.pkl")

pickle_table = pickle_module.load_table("students.pkl")

print("\nТАБЛИЦА ИЗ PICKLE")
print_table(pickle_table)


text_module.save_table(table, "students.txt")

print("\nТАБЛИЦА СОХРАНЕНА ВО ВСЕ ФОРМАТЫ")
