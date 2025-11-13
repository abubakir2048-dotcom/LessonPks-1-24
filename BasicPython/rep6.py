usl = """
1. Показать список барберов и их услуг.
2. Записаться на услугу к выбранному барберу.
3. Отметить запись по имени клиента.
4. Показать все записи.
5. Найти самого популярного барбера (у кого больше всего клиентов).
6. Выйти. """
barbers = {
    "Алия": {
        "Стрижка": 500,
        "Бритье": 300
    },
    "Давлет": {
        "Стрижка": 450, 
        "Осветление": 800
        },
    "Ахмед": {
        "Модная стрижка":700,
        "Укладка": 40
        }
}

print(usl)
zapis = {}
while True:
    req = input("Выберите действие: ")
    if req == '1':
        for name, haircut in barbers.items():
            print(name)
            for hair, price in haircut.items():
                print(f"    {hair}: {price}")
    elif req == '2':
        name = input("Введите ваше имя: ").title()
        barber = input("Введите имя барбера: ").title()
        if barber in barbers:
            for service, price in barbers[barber].items():
                print(f"  {service}:  {price}:сом")
            service = input("Выберите услугу барбера: ")
            time = input("Выберите время: ")
            priceService = barbers[barber][service]
            zapis[name] = {
                'Барбер': barber, 'Услуга':service,
                'Стоимость':priceService, 'время': time
            }
            print(zapis)
        else:
            print("Нет такого барбера")
    elif req == '3':
        name = input("Введите имя клиента: ").title()
        if name in zapis:
            del zapis[name]
            print("Успешно удалено")
            print(zapis)