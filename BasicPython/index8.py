def raz_park(park):
    while True:
        total = []
        age = int(input("Введите возраст: "))
        Nameticket = input("Введите название аттракциона: ").capitalize()
        if Nameticket == 'Стоп':
            print("Спасибо что посетили нас")
            break
        if Nameticket not in park:
            print("Такого аттракциона нет")
            continue
        if park[Nameticket]['места'] == 0:
            print("Мест больше нет")
            continue
        if age < park[Nameticket]['возраст']:
            print("Вам пока нельзя на этот аттракцион")
            continue
        ticketUser = int(input("количество билетов: "))
        if ticketUser > park[Nameticket]['места']:
            print("недостаточно мест, у нас сейчас ", park[Nameticket]['места'], "мест")
            continue
        if total > 1500:
            

parkList = {
    "Американские горки": {"цена": 500, "места": 5, "возраст": 12},
    "Колесо обозрения": {"цена": 300, "места": 8, "возраст": 0},
    "Комната страха": {"цена": 400, "места": 4, "возраст": 14},
    "Карусель": {"цена": 200, "места": 6, "возраст": 0},
}
raz_park(parkList)