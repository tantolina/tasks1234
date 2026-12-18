lines = []
for line in open("data.txt"):
    line = line.replace(",", " ")
    parts = line.split()

    numbers = [float(x) for x in parts[1:]]
    lines.append(numbers)

print("Количество строк в файле:", len(lines))

nomer = int(input("Введите номер строки: "))

numbers = lines[nomer - 1]

numbers.sort()
n = len(numbers)

if n % 2 == 1:
    median = numbers[n // 2]
else:
    median = (numbers[n // 2 - 1] + numbers[n // 2]) / 2

print("Медианное значение в этой строке:", median)