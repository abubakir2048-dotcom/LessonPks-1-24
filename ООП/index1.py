# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
#         self.is_available = True

#     def borrow(self):
#         if self.is_available:
#             self.is_available=False
#             return self.is_available
        

#     def retern_book(self):
#         self.is_available=True
#         return self.is_available
    

#     def info(self):
#         return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}, доступность: {self.is_available}"
    
# # book1 = Book('Война и мир', "Лев Толстой", 1867)
# # book1.borrow()
# # message = book1.info()
# # # print(message)
# # book1.return_book()
# # message = book1.info()
# # # print(message) 



# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance


#     def deposit(self, amount): #пополнение счета
#         if amount <= 0:
#             print("сумма должна быть положительной")
#             return
#         self.balance += amount
#         print(f"{self.owner} пополнение счет на {amount}сом, теперь у вас {self.balance}сом")



#     def withdraw(self, amount): #снятие со счета
#         if amount <=0:
#             print("Сумма должна быть положительной")
#             return
#         if amount <= 0:
#             print("Сумма должна быть положительной")
#             return
#         self.balance -= amount
#         print(f"{self.owner} снял со счета {amount}сом, теперь у вас {self.balance}сом")



#     def info(self):
#         return f"Владелец: {self.owner} Ващ баланс: {self.balance}сом"


# class Bank:
#     def __init__(self, name):
#         self.name = name
#         self.accounts = []

#     def open_account(self, owner):
#         account = BankAccount(owner)
#         self.accounts.append(account)
#         print(f"Открыть новый счет для {owner} в банке. {self.name}")
#         return account

#     def find_account(self, owner):
#         for acc in self.accounts:
#             if acc.owner == owner:
#                 print(f"{owner} зарегистрирован в банке")
#                 return acc 
#         print(f"Счет на имя: {owner} не найден")
#         return None

#     def transfer(self, from_owner,to_owner, amount):
#         from_acc = self.find_account(from_owner)
#         to_acc = self.find_account(to_owner)
#         if not from_acc or not to_acc:
#             print("Перевод невозможен")
#             return
#         if from_acc.balance < amount:
#             print("Недостаточно стредств")
#             return
#         from_acc.withdraw(amount)
#         to_acc.deposit(amount)
#         print(f"Перевод {amount}сом от {from_owner} к {to_owner} выполнен")


# bank = Bank("ПКС Банк")
# acc1 = bank.open_account('Шодияна')
# acc2 = bank.open_account('Абай')
# acc1.deposit(5000)
# acc2.deposit(1200)
# acc1.info()
# acc2.info()
# #############################





class Product:
    def __init__(self, name, price, quantity):
        self.name = name    
        self.price = price
        self.quantity = quantity  

    def buy(self, amount):
        if amount > self.quantity:
            print(f"Недостаточно {self.name}")
            return False
        self.quantity -= amount
        print(f"Покупка {amount}шт {self.name} офрмлен")
        return True
    

    def info(self):
        print(f"{self.name} - {self.price}сом, осталось: {self.quantity}")


class User:
    def __init__(self, name, balanse):
        self.name = name
        self.balance = balanse


    def buy_product(self, product, amount):
        total=product.price*amount
        if total>self.balance:
            print("Недостаточно средств")
            return
        if not product.buy(amount):
            return
        self.balance -= total
        product(f"{self.name} купил продукт {amount} шт за {total}")



    def info(self):
        print(f"Покупатель: {self.name}, Баланс: {self.balance}")

class Store:
    def __init__(self,name):
        self.name = name
        self.products = []


    def add_product(self, product):
        self.products.append(product)
        print(f"Товар {product.name} добавлен в магазин")

    def show_products(self):
        print("Наш магазин: ")
        for prod in self.products:
            prod.info()


store = Store('Молочная лавка')
milk = Product('Молоко', 120, 10)
chocolate = Product('Шоколад', 330, 10)
bread = Product('Хлеб', 30, 8)

        
        





# class User
#  • name — имя покупателя, balance — деньги на счёте
# Методы:
#  • buy_product(product, amount) — пытается купить товар, если хватает денег и товара
#  • info() — показывает баланс
# class Store
#  • хранит список товаров
#  • методы:
#  • add_product(product) — добавляет товар
#  • show_products() — выводит все товары