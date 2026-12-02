class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "F"

    def display(self):
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("------------------------")


class College:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        for student in self.students:
            student.display()


college = College()

s1 = Student(1, "Amit", 95)
s2 = Student(2, "Rahul", 80)
s3 = Student(3, "Priya", 65)
s4 = Student(4, "Sneha", 45)

college.add_student(s1)
college.add_student(s2)
college.add_student(s3)
college.add_student(s4)

college.display_students()
