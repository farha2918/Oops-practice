#classes are bblueprint of an object 
#Objects are data and behaviour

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

#--------------------------------------------------------------------

 # write a class to create a teacher deatils 
 # using method techer qualifiacation , salary , subject 

class Teacher_details:
    College = "SBS College"
    

def __init__(self, name:str , gender:str ) :
    self.name = name  
    self.gender = gender

def qualification(self):
    return f"The quaclification of {self.name} is masters"

@classmethod
def subject(cls):
    return f"The {cls.college} has good teachers"

c1 = Teacher_details('Farha','female')
print(c1.qualification)
