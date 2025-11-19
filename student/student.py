class student:

    class_year = 2024
    num_students = 0

    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        student.num_students += 1

student1 = student("Alice", 20)
student2 = student("Bob", 22)
student3 = student("Charlie", 19)
student4 = student("Diana", 21)
print(student.num_students)  

