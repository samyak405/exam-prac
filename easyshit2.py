class Student:
    school = "IMCC" #class variable

    def __init__(self,name):
        self.name= name
a = Student("Samyak")
b = Student("Scout")

print(a.school, b.school)

Student.school = "MEsIMCC"
print(a.school, b.school)