# 1 задание

name = input("Введите имя: ")
surname = input("Введите фамилию: ")
print("Hello ", name, surname)

# 2 задание

days = int(input("Введите количество дней: "))

hours = days * 24
minutes = hours * 60
seconds = minutes * 60

print("Часов:", hours)
print("Минут:", minutes)
print("Секунд:", seconds)

# 3 задание

line = input("Введите первую строку стихотворения: ")
print("Длина строки:", len(line))

start = int(input("Начальная позиция: "))
end = int(input("Конечная позиция: "))

print(line[start:end])