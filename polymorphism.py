 # Polymorphism:--
# -------------------

# Polymorphism is "One Interface, Many Forms"

# The same function name or the operator behaves differently
# depending on the object or data type.

# -----------------------
# Types of Polymorphism:-

    # 1) Function Polymorphism
    # 2) Operator Polymorphism
    # 3) Method Overriding
    # 4) Polymorphism with Inheritance
    # 5) Duck Typing
    # 6) Polymorphism using abstract base classes

#----------------------------

# Example
# 1) Function Polymorphism
# l1 = [1,2,3,4,5]
# str1 = "hello"
# tup1 = ('A', 'B', 'C')

# print(len(l1))
# print(len(str1))
# print(len(tup1))

#-----------------------
# 2) Operator Polymorphism
# str1 = "Hello"
# str2 = "World"

# x = 5
# y = 10

# print(x + y)  # Addition  
# print(str1 + str2)  #Concatination

#----------------------
# 3) Method Overriding
    # It occurs when a child class provides its own 
    # implementation of a method defined in the 
    # parent class.

#example
# class Animal:
#     def speak(self):
#         print("Animal makes sound")

# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")

# class Cat(Animal):
#     def speak(self):
#         print("Cat meows")

# animals = [Dog(), Cat(), Animal()]
# for animal in animals:
#     animal.speak()

#---------------------------------

# Create a class called employee
# Create classes called Admin, Manager, Lead, Intern
# Inherite employee into Admin, Manager, Lead , Intern
# and perform method overriding polymorphism

# class Employee:
#     def emp_info(self):
#         return "Hi I am an Employee of Company"
    
# class Admin(Employee):
#     def emp_info(self):
#         return "Hi I am an Admin of Company"
    
# class Manager(Employee):
#     def emp_info(self):
#         return "Hi I am a Manager of Company"
    
# class Lead(Employee):
#     def emp_info(self):
#         return "Hi I am a Lead of Company"
    
# class Intern(Employee):
#     def emp_info(self):
#         return "Hi I am an Intern of Company"
    

# employee_1 = Employee()
# admin_1 = Admin()
# manager_1 = Manager()
# lead_1 = Lead()
# intern_1 = Intern()

# staff = [employee_1, manager_1, lead_1, admin_1, intern_1]

# for s in staff:
#     print(s.emp_info())


# Human
# Patient


# @

# print(ord('@'))  #=> 64

# print(bin(64))   #=>1000000

# print(int('1000000', 2))   # => 64

# print(chr(64))  # => @

#-------------------------------

#  Method Overloading:-

# class Maths:
#     def add(self, num1, num2, num3=0):
#         return num1 + num2 + num3
    
# x = Maths()
# print(x.add(2, 3))
# print(x.add(2, 3, 4))


# class String_ops:
#     def concate(self, x:str, y='', z=""):
#         return x + y + z
    
# obj1 = String_ops()
# print(obj1.concate('Ram', ' Sitha', ' Jai'))


# Write a class with method overloading of Job Applicants.

# class Job:
#     def applicants(self, *args):
#         for applicant in args:
#             print(applicant)

# j1 = Job()

# j1.applicants('Navitha')


#------------------------------

# class Maths:
#     def multiply(self, *args:int):
#         product = 1
#         for num in args:
#             product = product * num
#         return product

# m1 = Maths()
# print(m1.multiply(1, 2, 4, 5, 6, 7, 8))

#----------------------------------

# class Just_fun:
#     def arrange_strings_in_order(self, *args:str):
#         list1 = []
#         for i in args:
#             if isinstance(i, str):
#                 list1.append(i)
#             else:
#                 pass
#         list1.sort()
#         return list1
    
# p1 = Just_fun()
# print(p1.arrange_strings_in_order('Navitha', 'Savitha', 'Kavitha', 'Babitha', 'Manvitha', 'Lavitha'))


#-------------------------------

# Write a class with method which takes varible 
# length key word arguments where key is studentname 
# and value is marks.

# This method will return all the passed students list in
# descending order.
# CRITERIA TO BE PASSED -> 40 or above 40 marks.
# NOTE: Marks should not be more than 100.

# class Timepass:
#     def get_passed_students_descending_order_list(self, **kwargs):
#         passed_students = []
#         for key, value in kwargs.items():
#             if value >= 40:
#                 passed_students.append(key)
#             else:
#                 pass
#         passed_students.sort(reverse=True)
#         return passed_students

# t1 = Timepass()
# print(t1.get_passed_students_descending_order_list(**{'Vinayak':34, 'Savitha':56, 'Johnson': 88, 'Anthony Reddy': 77, 'Monalisa Akinneni':12}))


#--------------------------------------

# def multiply(x, y):
#     return x * y

# o1 = multiply(2, 3)
# print(o1)

# o2 = multiply('Hi', 3)
# print(o2)

#---------------------------------------

# Polymorphism with Abstract base classes 

# from abc import ABC, abstractmethod
# from math import pi

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, length:float, width:float):
#         self.length = length
#         self.width = width
        
#     def area(self):
#         return self.length * self.width
    

# class Circle(Shape):
#     def __init__(self, radius:float):
#         self.radius = radius

#     def area(self):
#         return  pi * (self.radius ** 2)
    

# r1 = Rectangle(5, 3)
# print(r1.area())


# c1 = Circle(5)
# print(c1.area())


#------------------------

# class Animal:
#     def speak(self):
#         print("Animals do speak")


# class Dog(Animal):
#     def speak(self):
#         print('Dog Barks')


# class Cat(Animal):
#     def speak(self):
#         print('Cat Meow')


# Cat().speak()
# Dog().speak()
# Animal().speak()



#----------------------------------

class Animal:
    def speak(self):
        print("Animals do speak")


class Cat:
    def speak(self):
        print('Cat meow')


class Dog:
    def speak(self):
        print("Dog barks")


def make_sound(entity):
    entity.speak()

make_sound(Animal())
make_sound(Cat())
make_sound(Dog())