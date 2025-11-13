usl = """
1. Показать всех учеников.
2. Добавить ученика.
3. Добавить предмет.
4. Добавить оценку по премету ученика.
5. Показать все предметы и оценки ученика.
6. Посчитать среднюю оценку ученика.
7. Посчитать общюю среднюю оценку по всему классу.
8. Выйти. """
students = {
    "Иванов": {
       "Математика": [5, 4],
       "История": [3, 4]
    },
    "Петров": {
       "Физика": [4, 5],
       "Литература": [5]
    }
}
print(usl)
while True:
    req = input("Выберите действие: ")
    if req == '1':
        for name, predmets in students.items():
            print(name)
            for pred, bal in predmets.items():
                print(f"    {pred}: {bal}")
    elif req == '2':
        name = input("Добавить ученика: ")
        if name in students:
            print("Такой ученик уже есть")
        elif name not in students:
            students[name] = {}
            print("Успех")
    elif req == '3':
        name = input("К какому ученику: ")
        if name in students:
            predmet = input("Выберите предмет: ")
            students[name][predmet] = []
            print("Успех")
        else:
            print("Нет такого ученика")
    elif req == '4':
        name = input("К какому ученику: ")
        if name in students:
            predmet = input("Выберите предмет: ")
            if predmet in students[name]:
                ball = int(input("Сколько ставим: "))
                students[name][predmet].append(ball)
                print("Успех")
            else:
                print("Нет такого предмета")