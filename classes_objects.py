from functools import wraps
class student:
    collage = "piemr"
    def __init__(self,name,rollno):
        self.name = name 
        self.rollno = rollno
    def display(self): # Instance methods
        print(f"Student name is {self.name} and roll no is {self.rollno} and collage name is {self.collage}")
    @classmethod
    def update_collage_name(cls,updated_name):# Class method
        cls.collage = updated_name
    @staticmethod
    def greet(): # Static method
        print("Everything working smoothly")

s1 = student("ritisha",101)
print(hasattr(s1,'name')) # check is this object have this attribute
print(getattr(s1,'rollno','not found')) # if have this attribute then give me the value
collage_name = s1.collage
print(isinstance(collage_name,str)) # check type of an object
s1.display()
s1.update_collage_name("DAVV")
s1.display()
s1.greet()

""" Inheritance started """
# Single Inheritance
class Animal:
    @staticmethod
    def eat():
        print("animal eat")
class Cat(Animal):
    pass
c1 = Cat()
c1.eat()
# Multilevel Inheritance
class Vichel:
    @staticmethod
    def move():
        print("Move")
class Car(Vichel):
    @staticmethod
    def drive():
        print("drive")
class Electric_Car(Car):
    pass
c1 = Vichel()
c1.move()
c2 = Car()
c2.move()
c3 = Electric_Car()
c3.move()
c3.drive()
# Multiple Inheritance 
class keyboard:
    @staticmethod
    def keys():
        print("Keys")
class Cursor:
    @staticmethod
    def cursor():
        print('cursor')
class Laptop(keyboard,Cursor):
    @staticmethod
    def green():
        print("Hello World")
dell = Laptop()
dell.cursor()
dell.keys()
"""Encapsulation"""
class Student_deatails:
    def __init__(self,marks):
        self.__marks = marks
    def __is_pass(self):
        print("pass")
    def result(self):
        self.__is_pass()
s1 = Student_deatails(100)
s = s1.result
"""Iter and next Iterables"""
class MyNumbers:
    def __iter__(self):
        self.num = 1
        return self

    def __next__(self):
        if self.num <= 3:
            x = self.num 
            self.num += 1
            return x
        else:
            raise StopIteration
for i in MyNumbers():
    print(i)
# yield -  genrators
def genrator():
    yield 1
    yield 2
    yield 3
    yield 4
for x in genrator():
    print(x)
# Genrator expression in short 
nums = (x for x in range(1,6))
for i in nums:
    print(i)
# Decorators 
def green_us():
    '''This is the greeting function'''
    print("Hello WOrld")
def decorators(pera_func):
    @wraps(pera_func)
    def wrapper():
        print("Before function call")
        pera_func()
        print("After function call")
    return wrapper
dec = decorators(green_us) 
'''
@decorators
greet_us()
'''
dec()
print(green_us.__doc__)

