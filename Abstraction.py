 # ---------------------
#Abstracti 
# showing what an object can do , not how it does 

#why abstarction matters?
    # reduce complexity 
    # loosely coupled code -- it accepts other data type values not like java , which is tightly coupled code 
    # swap implementation easily 
    # enforce structure  in large system 
    # make code easier to test and  debug
# from abc import ABC, abstractmethod
# from math import pi
# class Circle(ABC): #Abstract class
#     @abstractmethod
#     def area(self):
#         pass
#     @abstractmethod
#     def perimeter(self):
#         pass
    
# class sphere (Circle):
#     def __init__(self,radius):
#         super().__init__()
#         self.radius = radius
#     def volume(self):
#         return (1.333 *pi*(self.radius**3))
#     def area(self):
#         return pi*(self.radius ** 2 )
#     def perimeter(self):
#         return 2*pi*self.radius
    
# s1 = sphere(5)
# print(s1.area())
# print(s1.perimeter())
# print(s1.volume())
import time
class NotificationService:
    def __init__(self, sender:str, message_body:str ,time:str):
        self.sender = sender 
        self.message_body = message_body
        self.time= time
    
    def send(self):
        print("Message is being sent...")
        time.sleep(3)
        print("Message has been sent.")

class EmailNotificationService:
    def __init__(self, reciever_email:str,sender:str,):
        super().__init__(self ,sender ,message_body,time ,reciever_email)
        self.sender = sender

# What is abstraction ?
    # Abstraction = Showing what an object can do, 
    # not how it does it.
    # 
    # 
    # Why Abstraction matters ?
        # Reduce Complexity
        # Write Loosely-Coupled Code
        # Swap Implementations easily
        # Enforce Structure in largeb systems
        # Make code easier to test and debug.

# from abc import ABC, abstractmethod
# from math import pi

# class Circle(ABC):   # Abstract Class
    
#     @abstractmethod
#     def area(self):
#         pass

#     @abstractmethod
#     def perimeter(self):
#         pass

# class Sphere(Circle):
#     def __init__(self, radius):
#         super().__init__()
#         self.radius = radius
#     def volume(self):
#         return (1.333 * pi * (self.radius**3))
    
#     def area(self):
#         return pi * (self.radius ** 2)
    
#     def perimeter(self):
#         return 2 * pi * self.radius 
    

# s1 = Sphere(5)
# print(s1.area())
# print(s1.perimeter())
# print(s1.volume())


#-----------------------------------------------------
from abc import ABC, abstractmethod
import time
import datetime

class NotificationService(ABC):
    def __init__(self, sender:str, message_body:str, time:str):
        self.sender = sender
        self.message_body = message_body
        self.time = time

    @abstractmethod
    def send(self):
        pass



class Email_Notification_Service(NotificationService):
    def __init__(self, sender, message_body, time, reciever_email):
        super().__init__(sender, message_body, time)
        self.sender = sender
        self.message_body = message_body
        self.time = time
        self.reciever_email = reciever_email

    def send(self):
        print("Email is being sent...")
        time.sleep(3)
        print("Email has been sent.")



# em1 = Email_Notification_Service('amulya@gmail.com','Please Visit our Brand new Store.', datetime.datetime.now(), 'swathi@gmail.com')
# em1.send()


class Message_Notification_service(NotificationService):
    def __init__(self, sender, message_body, time, reciever_phone_no):
        super().__init__(sender, message_body, time)
        self.sender= sender
        self.message_body = message_body
        self.time = time
        self.reciever_phon_no = reciever_phone_no
    
    def send(self):
        print("Message is being sent...")
        time.sleep(3)
        print("Message has been sent")


mn1 = Message_Notification_service('989898989', 'Come to Miriyalguda', datetime.datetime.now(), '6767676767')
mn1.send()


# Classes:-

class Xyz:
    z = 'Zebra'

    def __init__(self, p:int, q:str, r:list):
        self.p = p    # public
        self._q = q   # protected
        self.__r = r  # private

    def m1(self):
        return "Hello from m1 method of class Xyz"
    
    @classmethod
    def m2(cls):
        return "Hello from m2 method of Xyz"
    
    @staticmethod
    def m3():
        return "Hello From m3 omethod of Xyz"
    
    @classmethod
    def m4(cls):
        return f"The value of z is {cls.z}"
    
    @staticmethod
    def m5(y:int):
        return f"The value you provided for y is {y}"
    
    def acessor(self):
        return f"p = {self.p}\nq = {self._q}\nr = {self.__r}"
    
    def p_modifier(self, new_p:int):
        if new_p:
            self.p = new_p
        return f"You have successfully modied the value of p: {self.p}"
    
    def q_modifier(self, new_q:str):
        if new_q:
            self._q = new_q
        return f"You have successfully modied the value of q: {self._q}"
    
    def r_modifier(self, new_r:list):
        if new_r:
            self.__r = new_r
        return f"You have successfully modied the value of r: {self.__r}"
    
    
    

inst1 = Xyz(5, "Alia", [1, 2, 3])


inst1.r_modifier(100)

print(inst1.acessor())