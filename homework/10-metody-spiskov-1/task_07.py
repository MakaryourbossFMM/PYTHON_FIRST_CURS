# ДЗ 10, задача 7 «Два филиала» (средняя)
# Задачник, задача 3.10.7: https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p7
#
# Вводятся количество изделий первого филиала и их артикулы, затем то же для второго филиала. Соберите общий список: сначала изделия первого, потом второго. Выведите его и количество изделий: Всего: 5.
#
# Подсказка: extend() дописывает содержимое второго списка в конец первого.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   2
#   11
#   12
#   3
#   21
#   22
#   23
# Вывод:
#   [11, 12, 21, 22, 23]
#   Всего: 5
#
# Пример 2
# Ввод:
#   0
#   1
#   5
# Вывод:
#   [5]
#   Всего: 1
#
# Пример 3
# Ввод:
#   1
#   7
#   0
# Вывод:
#   [7]
#   Всего: 1

# Решение
first_count = int(input().strip())
first_items = []
for i in range(first_count):
    first_items.append(int(input().strip()))
second_count = int(input().strip())
second_items = []
for i in range(second_count):
    second_items.append(int(input().strip()))
first_items.extend(second_items)
print(first_items)
print(f"Всего: {len(first_items)}")
