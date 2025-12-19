# my_dict = {
#     1:{
#         1:{'firstname':'Fara', 'lastname':'Kureshi', 'address':'Ameerpet', 'Physics': 45, 'Chemistry':80, 'Maths':99},
#         2:{'firstname':'Sana', 'lastname':'Haidri', 'address':'Erragadda', 'Physics': 88, 'Chemistry':50, 'Maths':90}, 
#         3:{}
#     },
#     2:{
#         1:{},
#         2:{},
#         3:{}
#         }, 
#     3:{
#         1:{},
#         2:{}, 
#         3:{}
#         } 
#     }

# class Student:
#     def __init__(self, roll_no, std):
#         self.roll = roll_no
#         self.std = std
#     def student_fullname(self):
#         for i in my_dict:
#             if i == self.std:
#                 return f"Fullname of Student is {my_dict[self.std][self.roll]['firstname'] + ' ' + my_dict[self.std][self.roll]['lastname']}"
#             else:
#                 return f"NO Student With Stanadrd: {self.std} and Roll No: {self.roll}"
#     def percentage (self) :
#         for i in my
    

# s1 = Student(2, 1)
# print(s1.student_fullname())

my_dict = {
    1: {
        1: {
            'firstname': 'Fara',
            'lastname': 'Kureshi',
            'address': 'Ameerpet',
            'Physics': 45,
            'Chemistry': 80,
            'Maths': 99
        },
        2: {
            'firstname': 'Sana',
            'lastname': 'Haidri',
            'address': 'Erragadda',
            'Physics': 88,
            'Chemistry': 50,
            'Maths': 90
        },
        3: {
            'firstname': 'Ravi',
            'lastname': 'Teja',
            'address': 'Begumpet',
            'Physics': 70,
            'Chemistry': 65,
            'Maths': 85
        }
    },
    2: {
        1: {
            'firstname': 'Anita',
            'lastname': 'Sharma',
            'address': 'Madhapur',
            'Physics': 92,
            'Chemistry': 89,
            'Maths': 95
        },
        2: {
            'firstname': 'Kiran',
            'lastname': 'Reddy',
            'address': 'Kukatpally',
            'Physics': 60,
            'Chemistry': 75,
            'Maths': 80
        },
        3: {
            'firstname': 'Meena',
            'lastname': 'Patel',
            'address': 'Secunderabad',
            'Physics': 55,
            'Chemistry': 68,
            'Maths': 72
        }
    },
    3: {
        1: {
            'firstname': 'Arjun',
            'lastname': 'Varma',
            'address': 'Banjara Hills',
            'Physics': 85,
            'Chemistry': 78,
            'Maths': 88
        },
        2: {
            'firstname': 'Priya',
            'lastname': 'Nair',
            'address': 'Jubilee Hills',
            'Physics': 95,
            'Chemistry': 91,
            'Maths': 97
        },
        3: {
            'firstname': 'Rahul',
            'lastname': 'Gupta',
            'address': 'Somajiguda',
            'Physics': 66,
            'Chemistry': 72,
            'Maths': 74
        }
    }
}

class Student:
    def __init__(self, roll_no, std):
        self.roll = roll_no
        self.std = std
    def student_fullname(self):
        for i in my_dict:
            if i == self.std:
                return f"Fullname of Student is {my_dict[self.std][self.roll]['firstname'] + ' ' + my_dict[self.std][self.roll]['lastname']}"
            else:
                return f"NO Student With Stanadrd: {self.std} and Roll No: {self.roll}"


s1 = Student(2, 1)
print(s1.student_fullname())
