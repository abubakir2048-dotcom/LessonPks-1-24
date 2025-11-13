# Инкапсуляция - изолруем объект
# public - публичный
# _protected - защищены
# __private - приватный
# class Animal: #родительский класс
#     def __init__(self, name, age, color, gender):
#         self.name = name
#         self.__age = age
#         self.color = color
#         self.gender = gender


#     @property #декораторы
#     def age(self):
#         return self.__age
    

#     @age.setter #декораторы
#     def age(self, value):
#         if value > 0 and value <20:
#             self.__age = value

#     def info(self):
#         print(f"{self.name} Возраст: {self.__age} цвет: {self.color} Пол: {self.gender}")


#     def set_name(self, new_name):
#         self.name = new_name
#         return self.name
    
# class Cat(Animal):
#     def mau(self):
#         print("мяу-мяу")

# class Dog(Animal):
#     def gav(self):
#         print("гав-гав")


# cat1 = Cat('Felix', 2, 'рыжий', "самка")
# dog1 = Dog('Bobik', 3, 'черый', "самец")
# cat1.age = 12
# print(cat1.age)









##########################


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def buy(self, amount):
        if amount > self.quantity:
            print(f"недостаточно на складе")
            return 
        self.quantity -= amount
        print(f"куплено {amount}шт {self.name} успешно")
        
    def show_info(self):
        print(f"название: {self.name} цена: {self.price}сом. кол-во: {self.quantity}")

 


class FoodProduct(Product):
    def __init__(self, name, price, quantity, expiration_date):
        super().__init__(name, price, quantity)
        self.expiration_date = expiration_date

    def show_expiration(self):
        print(f"название: {self.name} срок годности до{self.expiration_date}")
    


class ElectronicsProduct(Product):
    def __init__(self, name, price, quantity, warranty_years):
        super().__init__(name, price, quantity)
        self.warranty_years = warranty_years

    def show_warranty(self):
        print(f" название: {self.name} гарантия до{self.warranty_years} лет")

hleb = FoodProduct('хлеб', 25, 50, 3)
apple = ElectronicsProduct('Apple pro m4', 225000, 6, 1)
hleb.show_expiration()
apple.show_warranty()
apple.buy(1)
hleb.buy(3)