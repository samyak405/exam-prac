class Employee:
    def __init__(self,name, emp_id, salary):
        self.name=name
        self.emp_id=emp_id
        self.__salary=salary
        if salary < 0:
            raise ValueError("Salary cannot be negative.")

    def get_salary(self):
        return self.__salary
    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = salary
    def display_info(self):
        print(f"Employee Name: {self.name}, Employee ID: {self.emp_id}, Salary: {self.__salary}")

e1 = Employee("Sam", 101, 30000)

e1.display_info()
print(e1.get_salary())

e1.set_salary(-35000)
e1.display_info()