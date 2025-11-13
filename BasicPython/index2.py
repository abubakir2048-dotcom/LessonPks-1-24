name = 'Shah'
age = 17
prof = 'Python developer'
bio = 'My name is '+ name + ', I am a '+ prof + ' my age is ' + str(age)
# конкатенация это сложение сртрок с помощью + 
print(bio)

###### функция format
name2 = 'Shah'
age2 = 17
prof2 = 'Python developer'
bio2 = 'My name is {0}, I am a {1} my age is {2}'.format(name2,prof2,age2)
# индексы начинаются с 0
print(bio2)
# f-строки (форматтирование сторки)
bio3 = f'My name is {name2}, I am a {prof2} my age is {age2}'
print(bio3)

# индексация строк 
s = 'Hello, World!'
print(s [0], s[7])
names = 'Руслан, Хадича, Алия'
print(names [0], names [8], names [16])
print(names. lower ()) 
print(names. upper ())
print(names [:: -1]) # реверс строки
# срезы [start:stop:step]
print(names[0:10:3]) # с 0 до 5 индекс

# если человек младше 16 лет, мы говорим, пока рано:
# елси человеку исполнилось 16 выше, но младше 18, тогда мы говорим ггтовься к службе 
# если человеку 18 лет и выше, то идем служить
# если человеку старше 45 лет и выше, мы говорим пора на пенсию
# если человеку старше 60 отдыхай 

age = int(input("Введите возраст: ")) 
if age >0 and age >16:
   print("пока рано")
elif age < 16 and age > 18:
   print("готовься")
elif age >= 18 and age < 45:
   print("идем служить")
elif age >= 45 and age < 60:
   print("пора на пенсию")
elif age > 60 and age <100:
   print("отдыхай")
else:
   print("ошибка")

   
   
number = int(input("пишите число:"))
if number % 2 == 0:
   print("четное")
elif number % 2 != 0:
   print("нечетное") 

