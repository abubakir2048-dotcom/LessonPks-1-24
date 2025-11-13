# name = input("Введите свое имя: ")
# print("Привет",',', (name),'!')
# #####


# age = int(input("Введите возраст: "))
# print("Вам через год исполнится ", age+1)



# a = 10
# b = 5
# print("Площадь прямоугольника", a*b)



# a = int(input("Первое значение: "))
# b = int(input("Первое Второе: "))
# c = int(input("Первое третье: "))
# print(type(a))
# print(type(b))
# print(type(c))


# text = input("Запишите предложение: ")
# probel = text.count(" ")
# print(len(text)-1)




# dict = "Python"
# pro = input("Введите строку: ")
# if dict in pro:
#     print("Да, это про Python")
# else:
#     print("Нет , не про Python")


# name = input("Введите имя и фамилию: ")
# print(str.title(name))


# text = input("Ведите текст: ")
# count_a = text.count("о", "а", "е", "ё", "и", "у", "ы", "э", "ю", "я")
# print(count_a)



# text = "Хорошего дня"
# po  = text.replace(' ', '_')
# print(po)




# number = int(input("пишите число:"))
# if number % 2 == 0:
#    print("четное")
# elif number % 2 != 0:
#    print("нечетное") 


# password = input("Введите пароль: ")
# if password == 'admin123':
#     print("Доступ разрешен")
# else:
#     print("Доступ запрещён")



# login = input("Введите логин и пароль: ")
# if len(login)  <= 8:
#     print("Должно быть минимум 8 символов")



# dollor = int(input("Введите сумму: "))
# kurs = 1==87
# print(dollor*87, 'сомов')




# dict = input("Введите пароль: ")
# dict2 = input("Повторите пароль: ")
# if dict==dict2:
#     print("Совпадают")
# else:
#     print("Разные")



while True:
    num1 = int(input("Введите первое число: "))
    simbol = input("Введите символ: ")
    num2 = int(input("Введите второе число: "))
    if simbol == '*':
        print(num1*num2)
        continue
    if simbol == '-':
        print(num1-num2)
        continue
    if simbol == '+':
        print(num1+num2)
        continue
    if simbol == '/':
        print(num1/num2)
        continue
