# *args - arguments
def add(*args):
    total = 0
    for i in args:
        total+=i
    print(total)
add(4,4,4,4,5,6,6)
######## **kwargs - keyword arguments
def pets(owner, **kwargs):
    print(owner)
    for k,v in kwargs.items():
        print(k,v)


pets('Aliya', cat='Felix', dog='Sharik', city='Manas', age=17)



##### комбинация
def demo(*args, **kwargs):
    print(args)
    print(kwargs)


demo(827642428487287, 7348,91, name='Gena', prof='Слесарь')
#############
class Student:
    def __init__(self, name, **kwargs):
        self.name = name
        self.kwargs = kwargs

    def info(self):
        print(f"name: {self.name}")
        for i,v in self.kwargs.items():
            print(f"{i} : {v}")

s = Student('Oleg', car='Gelik' )
#############


import re
my_str = 'wb7rwbvrw7787wirbhvw;r8676wrygih7678'
nums = [] #53,546,4356
numbers = re.findall('[0-9]+', my_str)
for i in numbers:
    nums.append(int(i))
print(nums)

##########
def fh():
    print("Привет ребята")

hello= fh
hello()
################
def gromko(text):
    return text.upper()

def tiho(text):
    return text.lower()

def speak(func, x):
    res = func(x)


print(speak(gromko, 'как дела гена?'))
print(speak(tiho, 'хорошо вася, сам как?'))


def inc(x):
    return x*2

def dec(x):
    return x/2

def oper(func, x):
    res = func(x)
    return res

print(oper(inc,6))
print(oper(dec,9))

############
def before_after(func):
    def wrapper():
        print("то что может работать до")
        func()
        print("то что может работать после")
    return wrapper
    
def say_hi():
    print("привет друг")

decorate = before_after(say_hi)
decorate()


#############
class Teacher:
    def __init__(self, name, phone):
        self.name = name
        self._phone = phone

    @property
    def phone(self):
        return self.__phone
    
    @phone.setter
    def phone(self, value):
        print("Сеттер сработал")
        self.__phone = value


    @phone.deleter
    def phone(self):
        print("Удалили номер deleter")
        del self.__phone


    def info(self):
        return f"{self.name} {self.__phone}"
    
t = Teacher('Ali', 770770770)
t.phone = 45
print(t.phone)
del t.phone
print(t.info())