my_dict = {
    1: { #1st stndrd
        1: { #rollno 1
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
    def __init__(self, roll_no, std): #constructer
        self.roll = roll_no
        self.std = std

    def student_fullname(self):
        if self.std in my_dict and self.roll in my_dict[self.std]:
            student = my_dict[self.std][self.roll]
            return f"Fullname of Student is {student['firstname']} {student['lastname']}"
        else:
            return f"No Student With Standard: {self.std} and Roll No: {self.roll}"

    def student_percentage(self):
        if self.std in my_dict and self.roll in my_dict[self.std]:
            student = my_dict[self.std][self.roll]
            total_marks = student['Physics'] + student['Chemistry'] + student['Maths']
            percentage = (total_marks / 300) * 100
            return f"{student['firstname']} {student['lastname']} got {percentage:.2f} %"
        else:
            return f"No Student With Standard: {self.std} and Roll No: {self.roll}"
        

s1 = Student(3, 3)
print(s1.student_fullname())
print(s1.student_percentage())