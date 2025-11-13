# новая тема
# try except - Исключение ошибок
while True:
    try:
        a = int(input('Первое значение: '))
    except ValueError:
        print("Пишите тоько числа!")
        continue
    simbol = input('+ - * / ** // % ')
    try:
        b = int(input('Второе значение: '))
    except ValueError:
        print("Пишите тоько числа!")
        continue
    if simbol == '+':
        print(a+b)
    if simbol == '/':
        try:
            print(a/b)
        except ZeroDivisionError:
            print("Ошибка, на ноль делить нельзя")