names = ['Noila' , 17, 'Nurislam', 16.6, 'Genas']
#  через функция type()можно проверить их тип , выйдет list-списки
#  len() функция которая считает сколько объектов
names[0] = 'Abai'
print(names[3])
print(names[3][2])
print(names[2:6])
print(len('adilet'))
names.append('Компьютер')
names.insert(3, 'airan')
names.remove('Nurslam')
names.pop(2)
print(len(names))
print(names)




contact_names = ['Ahmad', 'Malika', 'Abai', 'Shodiyana']
num_request = int(input("1-добавить имя\n2-удалить имя\n3-поиск имени\nВыберите действие:"))
if num_request ==1 :
    new_name = input("Введите имя:")
    contact_names.append(contact_names)
    print(contact_names)
elif num_request ==2 :
    new_name = int(input("Введите имя: "))
    contact_names.remove(new_name)
    print(contact_names)
elif num_request ==3 :
    new_name = int(input("Введите имя: "))
    if contact_names in (new_name) :
     print('Имя найдено')
    else: 
     print('Имя не найдено') 
     