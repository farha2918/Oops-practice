class office :
    branch = "New York"
    def __init__(self, name , area ):
        self.name = name
        self.area = area
    def office_info(self):
        return f" The office name is {self.name} and it is located at {self.area}" #IM CAN ACCESS IV
    def office_timings(self):
        return f"The office timings are 9am to 6pm in {office.branch}" #IM CAN ACCESS CV but using the class name
      # return f"The office timings are 9am to 6pm in {self.branch}" error because branch is CV not IV
    @classmethod
    def office_branch(cls):
        return f"The office branche is locatated at {cls.branch}"
    
    @staticmethod
    def office_greet(name):
        return f"Welcome to {name} office"
    @staticmethod
    def office_location():
        return f"The {office.branch} office is located in USA"
    
a1 = office("Tech Corp","Downtown")
print(a1.office_info())
print(a1.office_timings())
print(a1.office_branch())
print(a1.office_greet ("Tech Corp"))
print(office.office_greet ("Tech Corp"))  #-- this is a option to call static method without creating object

# . Bank Account

# Create a class BankAccount with:

# Attributes: account_holder, balance

# Methods:

# deposit(amount)

# withdraw(amount)

# display_balance()

# Problem Goal: Simulate basic banking operations.

class BankAccount:
    def __init__(self , account_holder:str, balance :eval):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self, amount:eval):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        return self.balance

# 2. Car

# Create a class Car with:

# Attributes: brand, model, fuel

# Methods:

# drive(km) → reduces fuel

# refuel(liters)

# get_status()

# Problem Goal: Track fuel usage in a car.

# 3. Student

# Create a class Student with:

# Attributes: name, roll_no, marks

# Methods:

# add_marks(mark)

# average_marks()

# display_result()

# Problem Goal: Manage student academic data.

# 4. Employee

# Create a class Employee with:

# Attributes: name, employee_id, salary

# Methods:

# give_raise(percent)

# get_annual_salary()

# Problem Goal: Handle salary calculations.

# 5. Book

# Create a class Book with:

# Attributes: title, author, is_issued

# Methods:

# issue_book()

# return_book()

# get_status()

# Problem Goal: Model a library book system.

# 6. Mobile Phone

# Create a class MobilePhone with:

# Attributes: brand, battery_level

# Methods:

# call(minutes)

# charge()

# battery_status()

# Problem Goal: Simulate phone battery usage.

# 7. Shopping Cart

# Create a class ShoppingCart with:

# Attributes: items (dictionary)

# Methods:

# add_item(name, price)

# remove_item(name)

# total_price()

# Problem Goal: Calculate cart totals.

# 8. Movie Ticket

# Create a class MovieTicket with:

# Attributes: movie_name, seat_no, price

# Methods:

# apply_discount(percent)

# print_ticket()

# Problem Goal: Represent a movie ticket system.

# 9. Weather Report

# Create a class WeatherReport with:

# Attributes: city, temperature

# Methods:

# update_temperature(temp)

# weather_status()

# Problem Goal: Simple weather monitoring.

# 10. Light Bulb

# Create a class LightBulb with:

# Attributes: is_on

# Methods:

# turn_on()

# turn_off()

# status()