  # Inheritance:-
    # Inheritance lets a class (child / subclass) acquire
    # the properties and behaviors (methods and attributes)
    # of another class(parent / base class).


# Why we need Inheritance:-
    # Code reuse
    # Logical heirarchy 
    # Polymorphism
    # Extensibility

class Mother:
    def __init__(self, color):
        self.color = color

    def my_color(self):
        return f"I am {self.color}"
    

class Daughter(Mother):
    def __init__(self, name, color):
        super().__init__(color)
        self.name = name
        self.color = color

    def my_nose(self):
        return f"My nose is small"


d1 = Daughter('Savitha', 'Whetish')

# print(d1.my_color())


# create class called Vehicle
    # propertise --> no_of_wheels, is_imported, type, is_automatic, 

class Vehicle:
    def __init__(self, no_of_wheels, is_imported, type_of_vehicle, is_automatic):
        self.no_of_wheels = no_of_wheels
        self.is_imported = is_imported
        self.type_of_vehicle = type_of_vehicle
        self.is_automatic = is_automatic



# Create another class called Truck
    # propertise --> color, vehicle_no, cargo_capacity

class Truck(Vehicle):
    def __init__(self, no_of_wheels, is_imported, type_of_vehicle, is_automatic, color, cargo_capacity, vehicle_no):
        super().__init__(no_of_wheels, is_imported, type_of_vehicle, is_automatic)
        self.no_of_wheels = no_of_wheels
        self.is_imported = is_imported
        self.type_of_vehicle = type_of_vehicle
        self.is_automatic = is_automatic
        self.color = color
        self.cargo_capacity = cargo_capacity
        self.vehicle_no = vehicle_no

    def my_truck_info(self):
        return f"My Truck is of color {self.color} and My Truck is for {self.type_of_vehicle} Load"


t1 = Truck(10, False, 'Heavy', False, 'Green', 5000, 'MH24AB2300')
print(t1.my_truck_info())

#-------------------------------------------------------

# class Parent:
#     def method1(self):
#         print("From Parent class method")

# class Child(Parent):
#     def method2(self):
#         print('From Child class method')


# c1 = Child()
# c1.method2()
# c1.method1()


#---------------------------


# class X:
#     def m1(self):
#         print("From Class X")

# class Y(X):
#     def v1(self):
#         print("From Class Y")
    

# x1 = X()
# x1.m1()

# y1 = Y()
# y1.v1()
# y1.m1()

#-------------------------

# class Animal:
#     def sound(self):
#         print("Animals do sound..")

# class Cat(Animal):
#     def is_carnivorous(self):
#         print("Cat is carnivorous")


# c1 = Cat()
# c1.is_carnivorous()
# c1.sound()