class Student:
    count=0
    
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks
        Student.count += 1
    def get_marks(self):
        return self.__marks
    def set_marks(self, marks):
        if marks < 0 or marks>100:
            raise ValueError("Marks should be between 0 and 100")

        self.__marks = marks
    def show(self):
        print(f"Name: {self.name}, Marks: {self.__marks}")

    @classmethod
    def get_count(cls):
        print(cls.count)
    @staticmethod
    def is_pass(marks):
        if marks >= 40:
            print("Pass")
        else:
            print("Fail")


s1 = Student("Alice", 85)
s2 = Student("Bob", 35)
s1.show()

s1.get_marks()
s2.get_marks()
s1.is_pass(s1.get_marks())
s2.is_pass(s2.get_marks())
Student.get_count()