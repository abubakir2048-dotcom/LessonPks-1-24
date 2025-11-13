names = ['Alia', 'Gena', 'Shodiyana', 'Abai', 'Shahzodbek']
male_names = ['Beka', 'Kadyrbek', 'Shahzodbek']
names[0] = 'rayana'
# методы списков
n = 'abdulvadud'
names.append(n.upper())
names.remove('abai'.title())
names.insert(1, 'Noila')
names.extend(male_names)
names.pop(1)
names.reverse()
# name.clear()
print(names.index('Shodiyana'))
print(names.count("Shahzodbek"))
print(names)

# tuple - кортеж - абсолютно похож на список, только неизменяемый тип данных, обозначается через круглые скобки, у него нет методов для изменения
names = ('Alia', 'Gena', 'Shodiyana', 'Abai', 'Shahzodbek')
# names[0]='rayana'
print(type(names))

# dict - dictionary - словарь {key:value} изменяемый тип данных, но здесь нет интексирования, только по ключам происходит работа
names_dict = {
    'Alia':703010101,
    'shodi':555345352,
    'abai':343545455,
    'mika':324532523,
}
print(names_dict)
names_dict['noila'] = 4546564564
del names_dict['mika']
print(names_dict)

# set - множество - неупорядоченных изменяемый тип данных, который хранит в себе только уникальные значения, они означаются также как dict черезьфигурные скобки, но без ключа и значения
# zoopark = {'begemot', 'krokodil', 'gena', 'begemot', 'snake', 'jiraf', 'tiger', 'lion'}
# zoopark.pop()
# zoopark.add('monkey')
# zoopark.remove('gena')
# print(zoopark)

# у нас список телефонных номеров, нам надо создать программу которая будет спрашивать действие:
# # 1-добавить имя и новый номер телефона
# 2-удалить номер телефона
# 3-поиск имени и вывод имени и телефона
# # 4-изменение имени и телефона

# contact_names = {
#     'Davlet':454654789,
#     'Aliya':786098123,
#     'Adilet':454123654
# }
# num_request = input("1-добавить имя и новый номер телефона\n2-удалить контакт\n3-поиск имени и вывод имени и телефона\n4-изменение имени и телефона\nВыберите действие: ")
# if num_request == '1':
#     new_name = input("Введите имя: ").title()
#     if len(new_name)>1 and len(new_name)<20:
#         new_phone = input("Введите номер: ")
#         if len(new_phone) == 9:
#             contact_names[new_name] = new_phone
#             print(contact_names)
#         else:
#             print("номер только 9 символов")
#     else:
#         print("имя от 2 и выше символов")
        
# elif num_request == '2':
#     print(contact_names)
#     del_name = input("Имя для удаления: ").title()
#     if del_name in contact_names:
#         contact_names.pop(del_name)
#         print(contact_names)
#     else:
#         print("нет такого контакта")
# elif num_request == '3':
#     search = input("имя для поиска:").title()
#     if search in contact_names:
#         print("Имя:", search,"номер:", contact_names[search])
#     else:
#         print("нет такого контакта")
# elif num_request == '4' :
#     choice = input('1-имя 2-номер:')
#     if choice == '1':
#         old_name = input("Введите старое имя: ")
#         if old_name in contact_names:
#             new_name = input("Введите новое имя: ")
#             contact_names[new_name] = contact_names.pop(old_name)
#             print(contact_names)
#         else:
#             print("нет такого контакта")
#     elif choice == '2':
#         name = input("Введите имя контакта: ")
#         if name in contact_names:
#             new_phone = input("Введите номер телефона: ")
#             if len(new_phone) == 9:
#                 contact_names[name] = new_phone
#                 print(contact_names)
#             else:
#                 print("только 9 симвлов")
#         else:
#             print("нет такого контакта")




# В ресторане есть меню блюд и меню напитков.
# Программа в цикле while True показывает меню действий:
# 1. Показать меню блюд
# 2. Показать меню напитков
# 3. Заказать блюдо
# 4. Заказать напиток
# 5. Показать корзину и итоговую сумму
# 6. Выйти
# Так пользователь сможет заказывать несколько раз и считать общую сумму.
# Меню ресторана
#  Домашка

# menu_food = {
# "Плов": 250,
# "Манты": 300,
# "Лагман": 280,
# "Шашлык": 400,
# "Бешбармак": 500
# }
# menu_drinks = {
# "Чай": 50,
# "Кофе": 120,
# "Кумыс": 150,
# "Айран": 80,
# "Сок": 100
# }
# cart = []

# while True:
#     print("\n1. Показать меню блюд")
#     print("2. Показать меню напитков")
#     print("3. Заказать блюдо")
#     print("4. Заказать напиток")
#     print("5. Показать корзину")
#     print("6. Выйти")

#     choice = input("Выберите действие: ")

#     if choice == "1":
#         print("\n--- Меню блюд ---")
#         for i, (name, price) in enumerate(menu_food.items(), 1):
#             print(i, name, "-", price, "сом")

#     elif choice == "2":
#         print("\n--- Меню напитков ---")
#         for i, (name, price) in enumerate(menu_drinks.items(), 1):
#             print(i, name, "-", price, "сом")

#     elif choice == "3":
#         print("\n--- Заказ блюда ---")
#         for i, (name, price) in enumerate(menu_food.items(), 1):
#             print(i, name, "-", price, "сом")
#         sel = input("Введите номер блюда: ")
#         if sel.isdigit():
#             num = int(sel)
#             if 1 <= num <= len(menu_food):
#                 name = list(menu_food.keys())[num-1]
#                 cart.append((name, menu_food[name]))
#                 print(name, "добавлен в корзину.")
#             else:
#                 print("Такого у нас нет, выберите правильно!")
#         else:
#             print("Такого у нас нет, выберите правильно!")

#     elif choice == "4":
#         print("\n--- Заказ напитка ---")
#         for i, (name, price) in enumerate(menu_drinks.items(), 1):
#             print(i, name, "-", price, "сом")
#         sel = input("Введите номер напитка: ")
#         if sel.isdigit():
#             num = int(sel)
#             if 1 <= num <= len(menu_drinks):
#                 name = list(menu_drinks.keys())[num-1]
#                 cart.append((name, menu_drinks[name]))
#                 print(name, "добавлен в корзину.")
#             else:
#                 print("Такого у нас нет, выберите правильно!")
#         else:
#             print("Такого у нас нет, выберите правильно!")

#     elif choice == "5":
#         if not cart:
#             print("\nКорзина пуста.")
#         else:
#             total = 0
#             print("\n--- Корзина ---")
#             for i, (name, price) in enumerate(cart, 1):
#                 print(i, name, "-", price, "сом")
#                 total += price
#             print("Итог:", total, "сом")

#     elif choice == "6":
#         print("До свидания!")
#         break

#     else:
#         print("Неверный выбор, попробуйте снова.")


libraly = {
    "Роман" : {"Война и мир": "Толстой", "Герой нашего времени":"Лермонтов"},
    "Фанастика": {"Мастер и Маргарита": "Булгаков"},
    "Поэзия": {"Евгений Онегин": "Пушкин"}
}

print(type(1/2))


dictl = {"name": "Mike", "salary": 8000}
temp = dictl. pop( "age" )
print ( temp)