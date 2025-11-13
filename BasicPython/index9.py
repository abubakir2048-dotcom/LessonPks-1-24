def hotel_booking(hotel):
    booking = []
    total = 0 
    while True:
        name = input("Имя: ").lower()
        if name == "стоп":
            print("Спасибо что зашли")
            break
        guest = int(input("Количество гостей: "))
        room = input("Какое хотите \nСтандарт, Комфорт или Люкс? ").title()
        if room not in hotel:
            print("Такого номера нет")
            continue
        if hotel[room]["места"] == 0:
            print(f'Номеров "{room}" больше нет')
            continue
        if guest > hotel[room]['макс_гостей']:
            print("Слишком много гостей для этого номера")
            continue
        nights = int(input("На столько ночей? "))
        if nights <= 0:
            print("Должно быть от 1го или больше дней")
            continue
        sums = hotel[room]["цена"] * nights
        total = total + sums
        hotel[room]['места'] -= 1
        booking.append(f"{room} {nights} = {sums} сом")
        print(total, "total")
        print(f"Вы {name} забронировали {room} на {nights} ночи, за {total} сом")


    if total > 20000:
        dis = total * 0.15
        total = total - dis
        print(f"Итоговая сумма: {total} сом со скидкой 15%")
    else:
        print(f"Итоговая сумма: {total} сом")


hotelList = {
    "Стандарт": {"цена": 3000, "места": 5, "макс_гостей": 2},
    "Комфорт": {"цена": 5000, "места": 3, "макс_гостей": 3},
    "Люкс": {"цена": 10000, "места": 2, "макс_гостей": 4},
}
hotel_booking(hotelList)
