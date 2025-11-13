# # Новая тема: Работа с файлами
# # mode - режим
# # r - read - чтение 
# # w - write - писать - создание нового файла, старый очищает
# # a - append - добавлять
# # x - создание нового файла, но если есть такая то вызов ошибка
# # b - binary - используется вместе с rb и wb
# # t - текстовый режим по умолчанию
# # open() функция во круг которого все крутится
# # file = open("имя_файла", "режим")

# # запись файла
# with open('data.txt', 'w') as file:
#     file.write("Урок по теме работа с файлами\n")
#     file.write("Шодияна в шарфе\n")
#     file.write("Абдулвадуд сегодня пришел\n") 


# with open('data.txt', 'r') as file:
#     content = file.read()
#     print(content)


# добавить новую запись в data.txt, без удаления старого
# with open('data.txt', 'a') as file:
#     file.write("Хороший день")


# Задача: "Блокот"
# Условие: Создай программу, которая:
while True:
    print("""
    1. добавляет заметку в файл
    2. Показывает все заметки
    3. Ищет заметку по слову
    4. Заканчивает работу по выбору пользователя""")
    choice = input("Выберите действие: ")
    if choice == '1':
        user_text = input("Что хотите добавить? ")
        with open('bloknot.txt', 'a') as file:
            file.write(f"{user_text}\n")
    elif choice == '2':
        with open('bloknot.txt', 'r') as file:
            text = file.read()
            print(text)
    elif choice == '3':
        search_name = input("какое слово ищете? ")
        with open('bloknot.txt', 'r', encoding='utf-8') as file:
            for word in file:
                if search_name.lower() in word.lower():
                    print("найдено", word.strip())
                    continue
                else:
                    print("нет такой заметки")





