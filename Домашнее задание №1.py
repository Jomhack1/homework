print("Вычисление расходов за неделю:")

monday = int(input("Расход за понедельник: "))
tuesday = int(input("Расход за вторник: "))
wednesday = int(input("Расход за среду: "))
thursday = int(input("Расход за четверг: "))
friday = int(input("Расход за пятницу: "))
saturday = int(input("Расход за субботу: "))
sunday = int(input("Расход за воскресенье:"))
total = monday + tuesday + wednesday + thursday + friday + saturday + sunday
average = total / 7
print("Общая сумма расходов:", total)
print(f"Средний расход:{average:.0f}")