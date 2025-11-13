# age = 20
# if age >= 18:
#     status = "Взрослый"
# else:
#     status = 'Несовершеннолетний'
#     print(status)
# ############# тернарный
#     status2 = "Взрослый" if age >= 18 else "несовершеннолетний"
#     print(status2)
# ##########
#     n = 5
#     if n >= 0:
#         print("positive")
#     else:
#         print("negative")
# ########### тернарный
# print("positive" if n >= 0 else "negative")
# ###########
# def ball_to_mark(ball):
#     return 'Отлично' if ball >= 90 else 'Хорошо' if ball >= 75 else 'удов' if ball >= 65 else 'неудов'
# print(ball_to_mark(76))
# ##########


# temperature = -5
# print(f"на улице {'тепло' if temperature >0 else 'холодно'}")


# ################## Генератор списков
# nums = []
# for i in range(100):
#     nums.append(i)
# print(nums)
# ############
# numbrs = [i for i in range(100)]
# print(numbrs)
# #################
# numbrs = [i for i in range(100) if i %2 ==0]
# print(numbrs)




######################

# Задача: "Банковский счет"
# Функционал:
# 1. Проверить баланс и покзывать сколько есть
# 2. Пополнить баланс и показывать сколько стало
# 3. Снать деньги и показывать сколько осталось
# 4. Выход
balance = 0
def get_balance():
    pass
def addSom(som):
    pass
def minSom(som):
    pass
while True:
    print("""
    1. Проверить баланс и покзывать сколько есть
    2. Пополнить баланс и показывать сколько стало
    3. Снать деньги и показывать сколько осталось
    4. Выход""")
    choice = input("Выберите действие: ")
    if choice == '1':
        print(balance)
    elif choice == '2':
        balances = int(input("Сколько хотите добавить? "))
        balance[balances] = {'сом'}
        print(balance)
