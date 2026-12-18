from datetime import datetime

months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
          "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]

data = []
for line in open("data_weather.txt"):
    nomer, date, temp = line.split()
    month = datetime.strptime(date, "%Y-%m-%d").month
    data.append((month, float(temp)))

count = [0] * 12
for i in range(1, len(data)):
    month_prev, temp_prev = data[i - 1]
    month_now, temp_now = data[i]
    if month_prev == month_now and temp_now > temp_prev:
        count[month_now - 1] += 1

result = []
for i in range(12):
    result.append((count[i], months[i]))

result.sort(reverse=True)

for cnt, name in result:
    print(name, ":", cnt)