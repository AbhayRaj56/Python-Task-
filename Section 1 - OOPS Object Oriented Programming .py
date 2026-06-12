# OOPs - Object Oriented Programming
# Task:1 - 
"""
Create a class Employee with: 
• Private variable __salary = 50000
• Method increment() fi salary += 10000
• Method deduct() fi salary -= 5000
• Method get_salary() fi print salary
Create 2 objects and call all methods on both.
"""
class Employee:
    def __init__(self):
        self.__salary = 50000

    def increment(self):
        self.__salary += 10000

    def deduct(self):
        self.__salary -= 5000

    def get_salary(self):
        print(self.__salary)
employee1 = Employee()
employee2 = Employee()
employee1.get_salary()  # Output: 50000
employee1.increment()
employee1.get_salary()  # Output: 60000
employee1.deduct()
employee1.get_salary()  # Output: 55000
employee2.get_salary()  # Output: 50000
employee2.increment()
employee2.get_salary()  # Output: 60000
employee2.deduct()
employee2.get_salary()  # Output: 55000


# Task : 2 
"""
Q2. Create Abstract class Vehicle with: 
• Abstract methods: start(), stop(), fuel_type()
Create 3 child classes:
• Car fi 'Car started' / 'Petrol'
• Bike fi 'Bike started' / 'Petrol'
• Tesla fi 'Tesla started' / 'Electric'
Create objects and call all methods.
"""
from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass
class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

    def fuel_type(self):
        print("Petrol")
class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")

    def fuel_type(self):
        print("Petrol")
class Tesla(Vehicle):
    def start(self):
        print("Tesla started")

    def stop(self):
        print("Tesla stopped")

    def fuel_type(self):
        print("Electric")
car = Car()
car.start()
car.fuel_type()
car.stop()
bike = Bike()
bike.start()
bike.fuel_type()
bike.stop()
tesla = Tesla()
tesla.start()
tesla.fuel_type()
tesla.stop()

# Task 3 - 
"""
Q3. Create a Hybrid Inheritance program: (3 Marks)
• Father: property(), business()
• Son(Father): study()
• Daughter(Father): dance()
• GrandChild(Son, Daughter): gaming()
Create object of GrandChild and call ALL methods
"""
class Father:
    def property(self):
        print("Father's property")

    def business(self):
        print("Father's business")
class Son(Father):
    def study(self):
        print("Son is studying")
class Daughter(Father):
    def dance(self):
        print("Daughter is dancing")
class GrandChild(Son, Daughter):
    def gaming(self):
        print("GrandChild is gaming")
grandchild = GrandChild()
grandchild.property()
grandchild.business()
grandchild.study()
grandchild.dance()
grandchild.gaming()

