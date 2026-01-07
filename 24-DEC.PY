# #classes are bblueprint of an object 
# #Objects are data and behaviour

# class Exam: # class header
#     subject = 'python' # class variable in class header
#     institute = 'Acharya coding school'

#     def __init__(self,total_marks :int ,duration:float): # construstor method 
#         self.total_marks = total_marks #instance variable
#         self.duration = duration 

#     def exam_info(self): #instance method 
#         return f"subject name :{self.subject}\n Institute name : {self.institute}\n total marks:{self.total_marks}\n duration:{self.duration}"
#     @classmethod
#     def subject_name(cls):
#         return f"subject of the exam is {cls.subject} " # cant use instanec variable here n class method
#     @staticmethod # dosent acces any data of the class
#     def greet(name):
#         return f"welcome {name}"
#     def just_check(self):
#         return self.exam_info()
#     def timepass(self): # instance methd can acces class method
#         return self.subject_name()
#     @classmethod
#     def one_more(cls): # class method cannot access instance methos
#         return cls.exam_info()
#     @classmethod
#     def wow(cls): #class methos can acces another class method
#         return cls.subject_name()
#     def meow(self): # instance method can access static method
#         return self.greet('hi')
#     def bhow (self):
#         return self.name # cannot access the static variable direcetly but we can access through its method only
#     @classmethod 
#     def hoho(cls): # class method can access static method
#         return cls.greet('haha')
#     @staticmethod
#     def hello(friend):
#         return f" my lovely friend {friend}"
#     @staticmethod
#     def nobita (): # static method can acces another static methos but only with use class method
#         return Exam.hello("hima vari")
    
# e1 =Exam(100,1.5)
# print(e1.nobita())

# #--------------------------------------------------------------------

#  # write a class to create a teacher deatils 
#  # using method techer qualifiacation , salary , subject 

# # class Teacher_details:
# #     College = "SBS College"
    

# # def __init__(self, name:str , gender:str ) :
# #     self.name = name  
# #     self.gender = gender

# # def qualification(self):
# #     return f"The quaclification of {self.name} is masters"

# # @classmethod
# # def subject(cls):
# #     return f"The {cls.college} has good teachers"

# # c1 = Teacher_details('Farha','female')
# # print(c1.qualification)

# class Teacher: #class header
#     school = "Oxford hyd central high school " # class variable
#     principle =  "Mr. John"
#     def __init__(self, name:str,subject:str,salary:eval,experiance:int): # constructor
#         self.name = name #instance variable
#         self.subject = subject
#         self.salary = salary
#         self.experiance = experiance
#     def teacher_info(self): #instance method
#         return f"The teacher name is {self.name}\n subject is {self.subject}\n salary is {self.salary}\n experiance is {self.experiance}"
#     # a method can have only one return statement
#     def school_info_instance(self): # instance method
#         return f"The school name is {self.school} and principle is {self.principle}"
#     #instance method cn acces instance variable and class variable
#     @classmethod
#     def school_info(cls): # class method
#         return f"The school name is {cls.school} and principle is {cls.principle}"
#     @classmethod
#     def teacher_info_class(cls): # class method
#         return f"The teacher name is {cls.name}"
#     #it is here accesing intance variable directly which is not possible
#     #class method can acces only class variable not instance variable
#     @staticmethod
#     def greet(name):
#         return f"welcome mister {Teacher.principle} to {name} school"
#     @staticmethod
#     def school_moto(motive):
#         print(motive.salary)
#         return f"The school moto is {motive}"  
#     #A static method cannot directly acces instance variables but can be accesed through class name
#     @staticmethod
#     # def school_address():
#     #     return f"the {self.school} is located at hyderabad"
#     # # static method cannot access instance variable directly

#     def school_address():
#         return f"the {Teacher.school} is located at hyderabad"
#     #  static method can access class variable through class name

#     @staticmethod
#     def fav_teacher(teacher_name): 
#         return f"My fav teacher is {teacher_name.name}"
#       # static method can access instance variable through object passed as argument
# a1=Teacher("Shiv kumar","Python",100_000,10)
# # print(a1.teacher_info())
# # print(a1.school_info())
# # print(Teacher.school_info())
# # print(a1.teacher_info_class()) # error because class method cannot acces instance variable directly
# # print(a1.school_moto("discipline")) # error because static method cannot acces instance variable directly
# # Teacher.school_moto(a1) #calling static method with class name
# # print(Teacher.school_address()) # calling static method with class name
# print(Teacher.fav_teacher(a1)) # calling static method with class name and passing object as argument

name = input("Farha")
print (f" The reversed of name farhs is {name[-1:2:]}")