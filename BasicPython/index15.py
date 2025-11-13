# Задача: "Учёт заказов ресторана"
# Условие:Напиши прошрамму, которая:
# 1. Добавляет заказ (блюдо, количество, цена)
# 2. показывает все заказы
# 3. Ищет заказы по названию блюда
# 4. Подсчитывает общюю выручку
# 5. Завершает работу по выбору пользователя
# Все данные сохраняются в файле orders.txt.
while True:
    total = 0
    print("""
        1. Добавляет заказ (блюдо, количество, цена)
        2. показывает все заказы
        3. Ищет заказы по названию блюда
        4. Подсчитывает общюю выручку
        5. Завершает работу по выбору пользователя""")
    choice = input("выберите действие: ")
    if choice == '1':
        menu = input("что хотите добавить? ")
        quantity = int(input("количесвто "))
        price = input("цена ")
        with open('order.txt', 'a', encoding='utf-8') as file:
            file.write(f"{menu} {quantity} шт - {price} сом\n")
    elif choice == '2':
        with open('order.txt', 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
    elif choice == '3':
        search_name = input("какое слово ищете? ")
        with open('order.txt', 'r', encoding='utf-8') as file:
            for word in file:
                if search_name.lower() in word.lower():
                    print("найдено", word.strip())
                    continue
    elif choice == '4':
        with open('order.txt', 'r', encoding='utf-8') as file:
            for line in file:
                lines = line.split('-')
                if len(lines) == 2:
                    price = lines[1].strip().split()[0]
                    total += float(price)
            print(f"Общая выручка: {total} сом")
    elif choice == '5':
        print("Спасибо")
        break
   