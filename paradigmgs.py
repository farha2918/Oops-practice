# Write a program to get the area of circle.
# Write a program to get the circumference of circle.
# write a program to get the first odd number from list.


# ------------------PROCEDURAL-------------------

#Circle Area Formula:-  Pi * (radius ** 2)

# from  math import pi

# radius = eval(input("Enter radius of circle: "))
# area = pi * (radius ** 2)
# print(f"Area of Circle whose radius is {radius}: {area}")

# from math import pi

# radius = int(input ("enter the radius:"))
# area= pi * radius**2
# print (area )


# # Circle Circumference Formula: 2* pi * radius

# circumference = 2 * pi * radius
# print(f"Circumference of Circle whose radius is {radius}: {circumference}")



# l1 = [12, 22, 46, 77, 90, 55, 100, 101]

# for i in l1:
#     if i % 2 != 0:
#         print(i)
#         break
#     else:
#         pass



#---------------------FUNCTIONAL----------------------
# from math import pi

# def area_of_circle(radius:int):
#     area = pi * (radius ** 2)
#     return area

# def circumference_of_circle(radius:int):
#     circumference = 2 * pi * radius
#     return circumference

# def get_first_odd_from_list(l1:list):
#     for i in l1:
#         if i % 2 != 0:
#             return i
#             break
#         else:
#             pass

# a1 = area_of_circle(5)
# print(a1)

# from math import pi 

# def areaofcircle (radius:int):
#     area = pi* (radius**2)
#     return area 

# r1 = areaofcircle(8)
# print (r1)

# c1 = circumference_of_circle(10)
# print(c1)

# odd1 = get_first_odd_from_list([12, 66, 90, 45, 22, 100, 780])
# print(odd1)



#-----------------Object Oriented--------------------
# from math import pi

# class Circle:    # Class Header
#     def __init__(self, radius): #to initialize arguments   # Constructor / magic method / intializer / dunder /  special method
#         self.radius = radius      #self referce to its own values # Intialization of property / data / attribute / argument / parameter
    
#     def area_of_circle(self):
#         area = pi * (self.radius ** 2)
#         return area
    
#     def circumference_of_circle(self):
#         circumference = 2 * pi * self.radius
#         return circumference #used only in functions and methods
    


# c1 = Circle(5)
# print(c1.area_of_circle())
# print(c1.circumference_of_circle())

from math import pi 
class circle:
    def __init__ (self,radius):
        self.radius= radius 
    def area_of_circle(self):
        area = pi *(self.radius **2)
        return area 
    def circumference (self):
        circumference = 2*pi *self.radius
        return circumference
c1 = circle(8)
print (c1.area_of_circle())
print(c1.circumference())