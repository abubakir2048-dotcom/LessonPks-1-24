# функции
#     1 встроенные функции
#          print() input() int() float() bool() str() set() list() dict() tuple() len() type()
#     2 пользовательские функции - то что мы пишем черезм def
# Функция - это кусочек кода который мы можем один раз написать, а потом вызывать и использовать сколько угодно.
# Она помогает:
# 1) не повторять один и тот же код
# 2) удобно передавать данные внутрь и получать результат
# 3) делает программу аккуратнее и понятнее
# def - используется только когда когда мы создаем функцию, а вызов функции делает через имя функции и круглые скобки ()

# функция без аргументов
def HelloPrint():
    return 'Hello world'

print(HelloPrint())

# функция с аргументами
def HelloPrint(name):
    return f'Добро пожаловать уцы {name}'

# print(HelloPrint(input("введите свое имя:")))


# калькулятор
def calculator(num1, num2, simbol):
    while True:
        if simbol == '+':
            return num1 + num2
        elif simbol == '-':
            return num1 - num2
        elif simbol == '*':
            return num1 * num2
        elif simbol == '/':
            try:
                return num1/num2
            except ZeroDivisionError:
                return "Ошибка, на ноль делить нельзя"
        elif simbol == '//':
            return num1 // num2
        elif simbol == '**':
            return num1 ** num2
        elif simbol == '%':
            return num1 % num2
        else:
            return "Введите только + - * / // ** %"
        
# a = int(input('первое: '))
# b = int(input("второе: "))
# c = (input("символ: "))        
# # print(calculator(a,b,c))





# menuList = {
#     "бургер": 300,
#     "пицца": 400,
#     "салат": 200,
#     "суп": 180,
#     "чай": 30
# }

# def order(menuDef):
#     total = 0 #итог сумма
#     ordered = [] # список заказанных блюд
#     while True:
#         item = input("Что закажете? ")
#         if item == 'стоп':
#             break
        # elif item in menuDef:
        #     # total = total+menuDef[item]
        #     total += menuDef[item]
        #     ordered.append(item)
        # elif item not in menuDef:
#             print('Такого блюда нет')

#     print('Ваш заказ: ', ordered)
#     print('итог сумма: ', total)

# # order(menuList)



# library = {
#     "Гарри Поттер": 3,
#     "Властелин колец": 2,
#     "Мастер и Маргарита": 1,
#     "1984": 4,
#     "Три мушкетёра": 2
# }

# def library_system(library):
#     while True:
#         spisok_books = []
#         book = input("Какую книгу хотите взять? ")
#         if book == 'стоп':
#             break
#         if book not in library:
#             print("Такой книги нет")
#         elif library[book] == 0:
#             print('эта книга закончилась')
            


# library_system(library) 