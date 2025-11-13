a = 2
b = 23
if a > b:
   print(a)
elif b > a:
   print(b)
#####



   x = -4
   if x > 0:
      print("Положительное")
   elif x < 0:
      print("Отрицательное")
#####

y = -5
print(y*-1)
print(abs(y))
#####

n = 6
if n > 100:
   print("-")
elif n > -100:
   print("+")


sezon = 6
if sezon in (9,10,11):
    print("осень")
elif sezon in (12,1,2):
    print("зима")
elif sezon in (3,4,5):
    print("весна")
elif sezon in (6,7,8):
    print("лето")
    ######


w, x, z = 3,2,0
if w and x and z > 10:
    print("no")
elif w and x and z < 10:
    print("yes")
######

a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))
print((a > 0) + (b > 0) + (c > 0))


