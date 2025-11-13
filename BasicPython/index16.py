filename = 'spam.txt'
url = 'http://www.python.org'

if filename.endswith('.txt'):
    print("Это текстовый шаблон")

if url.startswith(('http://', 'https://')):
    print("Это корректный URL")



import random
num = 0
a = random.randint(1,100)
while True:
    
   
    boy = int(input("угадай число: "))
    num += 1
    
    if a< boy :
     print("число должно быть ниже")
     
    if a > boy:
        print("число должно быть выше")
    if a == boy:
       print("Молодец")
       break
    else:
        print("Ты не угадал")
        continue
print(num)