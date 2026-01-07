#principles of OOPS in python
# oops : object oriented programming in python is all about modeling real world entities using classes and objects
# organising code so it is modular, scalability ,reusable, and maintainable 

# four main principles of OOPS
# 1. Encapsulation
# 2. Abstraction
# 3. Inheritance
# 4. Polymorphism

# 1. Encapsulation
# hiding unnecessary details from the user and exposing only the essential features of an object
# helps in data hiding and prevents unauthorized access to internal data of an object
# Bundling data and methods together and controlling access to them.
# encapsulation protects the internal state of an object from unintended interference and misuse

#why encapsulation is important
    # data protection-- prevents external code from directly accessing and modifying internal data
    # makes code easier to debug and maintain by providing a clear interface for interacting with objects
    # clearly defines how an object can be used and what operations are allowed on it

# Encapsulation in python using access modifiers, access specifiers or naming conventions :-
# public ->var--> : accessible from anywhere
# protected ->_var--> : accessible within the class and its subclasses -- internal use only -- can be changed 
# private -->__var--> : accessible only within the class -- cannot be accessed or modified directly from outside the class
               #name -mangled and harder to access -- used to prevent accidental modification
# class Insta_account:
#     is_personal = True          # class variable
#     def __init__(self, profile ,post,story):
#         self.profile = profile          # public  instance variable -- is accsible inside and outside the class
#         self._post = post               # protected instance variable
#         self.__story = story            # private instance variable

#     def account_info(self):
#         return f"Account type: {self.is_personal}\nprofile:{self.profile}\nAccount posts:{self._post}\nAccount story:{self.__story}"
#     def access_story(self):
#         return f" account story: {self.__story}"              # accessing private variable within the class using method
# farha_insta = Insta_account("farha_123", 150, 20)
# # print(farha_insta.account_info()) #
# # print(farha_insta.profile)          # accessing public variable
# # print(farha_insta._post)           # accessing protected variable (not recommended)
# # # print(farha_insta.__story()) # -- this will throw error as __story is private variable and cannot be accessed directly from outside the class
# #two options to access private variable from outside the class
# # print(farha_insta.access_story())  # accessing private variable using a special method
# print(farha_insta._Insta_account__story) # accessing private variable using name mangling (not recommended)

#Wrie a class for book -> use all types of variable and implement encapsulation 
class Book:
    Book_author = "KMDAS"   # class variable public
    def __init__(self ,book_name:str, published_on:str,price:eval):
        self.book_name = book_name          # public instance variable
        self._published_on = published_on 
        self.__price = price
    def book_info(self):
        return f"Book name :-{self.book_name}\nBook author"