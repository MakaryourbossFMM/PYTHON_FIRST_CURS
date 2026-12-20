# ДЗ 9, задача 5 «Номер поезда и вагона» (базовая)
# Задачник, задача 3.9.5: https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p5
#
# Билет закодирован строкой из 8 символов: символы 0–3 — номер поезда, символ 4 — класс вагона (буква), символы 5–6 — номер вагона, символ 7 — буква места. Вводится такая строка, например 0123A07B. Выведите Поезд 0123, вагон 07, класс A, место B.
#
# Подсказка: Одиночный символ тоже можно вырезать срезом: slice(4, 5).
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   0123A07B
# Вывод:
#   Поезд 0123, вагон 07, класс A, место B
#
# Пример 2
# Ввод:
#   0750K12C
# Вывод:
#   Поезд 0750, вагон 12, класс K, место C

# Решение
# Решение
train_ticket = input()
train_number_slice = train_ticket[0:4]
wagon_class_slice = train_ticket[4:5]
wagon_number_slice = train_ticket[5:7]
seat_letter_slice = train_ticket[7:8]

print(f"Поезд {train_number_slice}, вагон {wagon_number_slice}, класс {wagon_class_slice}, место {seat_letter_slice}")
