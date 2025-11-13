# Атрибуты приватные:
#  __owner — владелец счёта
#  __pin_code — пин-код (задаётся при создании)
#  __balance — баланс (по умолчанию 0)

# Методы:
#  1. get_balance(pin) — возвращает баланс, если пин-код правильный
#  2. deposit(dengi) — пополнение счёта (не требует пин-кода)
#  3. withdraw(dengi, pin) — снимает деньги, если хватает средств и пин-код правильный
#  4. change_pin(old_pin, new_pin) — смена пин-кода (проверяет старый пин)
#  5. info() — выводит имя владельца и “закрытый” баланс (например, "Баланс: **** сом")
# @property

class BankAccount:
    def __init__(self, owner, pin_code, balance):
        self.__owner = owner
        self.__pin_code = pin_code
        self.__balance = balance
        
    def get_balance(self, pin):
        if pin != self.__pin_code:
            print("неверный пин-код")
            return
        return self.__balance
    
    def deposit(self, dengi):
        self.__balance += dengi
        print(f"счет пополнен на {dengi} сом")

    
    def withdraw(self, dengi, pin): 
        if pin != self.__pin_code:
            print("неверный пин-код")
            return
        if  dengi <= 0:
            print("Сумма должна быть положительной")
            return
        self.balance -= dengi
        print(f"{self.owner} снял со счета {dengi}сом, теперь у вас {self.balance}сом")


    def change_pin(self, old_pin, new_pin):
        self.old_pin = new_pin
        return self.old_pin
    

    def info(self):
        print(f"имя: {self.__owner} баланс: {self.__balance}сом.")
        


account = BankAccount('Шах', "1234", 5000)
account.info()
account.deposit(4000)
print(account.get_balance("1234"))
account.withdraw(3000, "1234")
account.change_pin("1234", "0000")
print(account.get_balance("0000"))
