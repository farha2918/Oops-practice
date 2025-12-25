# OOP:- Object Oriented Programming
# OOP it programs everything which is 
# tangible and intangibe.

# OOP brings reusibility in code base

# OOP fundamental building blocks are classes.

# Classes are combination of variables and methods.







#--------------------------------------------------------------

# Object:-  Handbag
    # material, color, partitions, size, shape, brand, price, 

    # total_capacity in cum
    # detailed_info
    # total_taxes

#--------------------------------

# Object :- Person


# class Person:
#     def __init__(self, name:str, age:int, weight:eval, height:eval, gender:bool):
#         self.name = name
#         self.age = age
#         self.weight = weight
#         self.height = height
#         self.gender = gender
#     def bmi(self):
#         my_bmi = self.weight / (self.height ** 2)
#         return my_bmi
    
#     def personal_info(self):
#         return f"Hello, My name is {self.name} my bmi is {self.bmi()}"
    

# p1 = Person("Zarin", 45, 78, 1.23, 1)
# print(p1.bmi())
# print(p1.personal_info())


# p2 = Person(age=34, name="Shalini", height=0.987, weight=88,  gender=1)
# print(p2.personal_info())



class Bank_account:
    bank = "SBI"                      # Class Variable

    def __init__(self, balance):      # Constructor
        self.balance = balance        # instance variable   , initalization of variables 

    def deposit(self, amount:eval):   # Instance Method
        if amount <= 0:
            raise ValueError("Negative amount is not permisible")
        else:
            self.balance += amount

        return self.balance
    
    def withdrawl(self, amount:eval):  # Instance Method
        if amount <= 0:
            raise ValueError("Negative amount is not permissible")
        else:
            self.balance -= amount
        return self.balance
    
    @staticmethod
    def greet(name):
        return f"Welcome to our bank Mrs/ Mr {name}"


b1 = Bank_account(5000) # instance 

print(b1.deposit(1000))
print(b1.withdrawl(2500))

print(b1.balance)
print(b1.greet("Koma"))

# 1. Bank Account

# Create a class BankAccount with:

# Attributes: account_holder, balance

# Methods:

# deposit(amount)

# withdraw(amount)

# display_balance()

# Problem Goal: Simulate basic banking operations.
# bank = "SBI"
# class Bank_account:
#     def __init__(self,account_holder , balance):
#         self.account_holder = account_holder
#         self.balance = balance
#     def deposit (self,amount:eval):
#         self.

