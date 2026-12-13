
line = input("Введите первую строку стихотворения: ")
print("Длина строки:", len(line))

start = int(input("Введите начальную позицию: "))
end = int(input("Введите конечную позицию: "))

print(line[start:end+1])