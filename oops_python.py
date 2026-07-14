# oop(object oriented programming)

#Example:car
# 1)create a Design for CAR -> class
# 2)To create a class aReal product ->object

# create a class ->like a design / blueprint
# create an object ->like a real thing made from that design
"""
class car:
    name="tobi"
    color="orange"

c1=car()
print(c1.name)
print(c1.color)    

class student:
    def studentDetails(self):      #self means current object and it connects object to class
        print("hello") 

s1=student()
s1.studentDetails()        

#self real usage
class car:
    name="tudo"
    color="red"

    def speed(self):
        print(self.name,self.color)
        print("200kmph")
c1=car()
c1.speed()        
"""

# __init__ is a special method (constructor)
# __init__ runs automatically when an object is created
#self stores data inside object
"""
class car:
    name="BMW"
    color="red"

    def __init__(self):
        print(self.name,self.color)
        print("200kmph")
        
c1=car()



class cars:
    wheels=4

    def __init__(self,name,speed):
        self.name=name
        self.speed=speed
    def display(self):
        print(self.wheels,self.name,self.speed)    
c2=cars("BMW","200kmph") 
c2.display()       

print("\n")

c3=cars("volvo","100kmph")
c3.display()
"""


#encapsulation

# Bank-1000 , Deposit-Money , Show Balance

#   without encapsulation

"""
class Bank:
    def __init__(self):
        self.balance=1000

    def show_balance(self):
        print(self.balance)

    def deposite(self,amount):
        self.balance+=amount
b=Bank()
b.deposite(200)
b.show_balance()

b.balance=0
b.show_balance()

#with        using encapsulation

#  encapsulation means protecting data inside a class.
#  it allows access to data only through class method,not directly.
#  it helps keep data safe, controlled, and secure.

class Bank:
    def __init__(self):
        self.__balance=1000  #(__)  private

    def show_balance(self):
        print(self.__balance)

    def deposite(self,amount):
        self.__balance+=amount
b=Bank()
b.deposite(200)
b.show_balance()

b.__balance=0
b.show_balance()
"""

#inheritance

#without inheritance (code Duplication):
#  Developer -> work(),code()   
#  Tester -> work(),test()

#with  inheritance:
# inheritance allows a child class to use the properties and methods of a parent class
# it helps in code reuse and reduces duplicate code
#it makes programs organized and easy to maintain
"""
class employee:
    def work(self):
        print("employee is working")

class developer(employee):
    def code(self):
        print("Developer is coding")

class tester(employee):
    def  test(self):
        print("tester is testing the app")                

d=developer()
d.work()
d.code()
"""


# Polymorphism
# polymorphism allows different classes to use the same method name but perform different actions.
# when a child class has the same method name,python calls the child,s method first.
"""
class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def work(self):
        print("Developer writes code")

class Tester(Employee):
    def work(self):
        print("Tester tests software")

Developer().work()
Tester().work()
"""


# Abstraction
  # Abstraction means hiding implementation details and showing only the essential features.
  # Abstraction Using abc Module -> Python provides the built-in Abstract Base Class (ABC) module.
  #  from abc import ABC, abstractmethod        
  #        where ABC → Abstract Base Class ,
  #              @abstractmethod → Method that must be implemented by child classes
"""
from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car Started")

Car().start()

"""

li=[3,2,4,5,63,9,6,26,18]
ans=0
for i in li:
    if i%3==0 and i%2==0:
        print(i)
        ans+=i
print(ans)