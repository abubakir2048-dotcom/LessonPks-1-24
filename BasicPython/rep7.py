def TourAgent(tours, servises):
    total = 0
    orders = []
    name = input("Ваше имя: ")
    age = int(input("Ваш возраст: "))
    while True:
        print("Доступные туры: ")
        for key, val in tours.items():
            print(key,val['цена'],val['min_age'],val['длительность'],val['количество'])
        choise = input("Выберите тур: ").capitalize().strip()
        if choise == 'стоп':
            break
        if choise not in tours:
            print("Такого тура нет")
            continue



        # бронировали
        total += tours[choise]['цена']
        orders.append((choise,tours[choise]["цена"]))
        print(f"Клиент: {name} взял(а) тур на {choise} за {total}$")
        print(orders)
        

tours = {
    'Тайланд': {'цена':500, 'min_age':16, 'длительность':5, "количество":6 },
    'Италия': {'цена':1100, 'min_age':18, 'длительность':3, "количество":10 },
    'Турция': {'цена':400, 'min_age':16, 'длительность':7, "количество":9 },
}
services = {
    'Страховка': 300,
    'экскурсия': 100,
    'трансфер': 200,
}
TourAgent(tours, services)