# Задача: Система авиабронирования
# Создай программу, используй классы, инкапсуляцию и взаимодействие объектов.
# Программа должна позволять: добавлять и удалять рейсы, покупать и отменять билеты, изменять параметры рейса, рассчитывать общую выручку, показывать статистику.
# Класс Flight: Отвечает за конкретный рейс. Содержит: направление (route), количество мест эконом и бизнес, цены,количество проданных билетов,методы для продажи, отмены и изменения данных.
# Класс Airline: Управляет всеми рейсами: список (или словарь) всех рейсов, методы добавления, удаления, поиска и статистики.
# Класс Client, Сохраняет данные клиента и купленного билета.


class Flight:
    def __init__(self, route, economy_seats, business_seats, price_economy, price_business):
        self.__route = route
        self.__economy_seats = economy_seats
        self.__business_seats = business_seats
        self.__price_economy = price_economy
        self.__price_business = price_business
        self.__sold_economy = 0
        self.__sold_business = 0

    @property
    def route(self):
        return self.__route


    def sell_ticket(self, ticket_type: str):
        if ticket_type == "economy":
            if self.__sold_economy < self.__economy_seats:
                self.__sold_economy += 1
                return self.__price_economy
            else:
                print("Нет мест в эконом-классе.")
        elif ticket_type == "business":
            if self.__sold_business < self.__business_seats:
                self.__sold_business += 1
                return self.__price_business
            else:
                print("Нет мест в бизнес-классе.")
        else:
            print("Неверный тип билета.")
        
    def cancel_ticket(self, ticket_type: str):
        if ticket_type == "economy" and self.__sold_economy > 0:
            self.__sold_economy -= 1
        elif ticket_type == "business" and self.__sold_business > 0:
            self.__sold_business -= 1
        else:
            print("Нет билетов для отмены.")


    def update_info(self, route=None, economy_seats=None, business_seats=None, price_economy=None, price_business=None):
            if route: self.__route = route
            if economy_seats: self.__economy_seats = economy_seats
            if business_seats: self.__business_seats = business_seats
            if price_economy: self.__price_economy = price_economy
            if price_business: self.__price_business = price_business
