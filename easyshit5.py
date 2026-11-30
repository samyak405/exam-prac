class Animal:
    def eat(self):
        print("Eating...")

class Dog(Animal):
    def bark(self):
        print("Barking...")

d=Dog()
d.eat()
d.bark()

class Model:
    def __init__(self, name):
        self.name = name

class Car(Model):
    def __init__(self, name, model):
        super().__init__(name)
        self.model = model
    def display(self):
        print(f"Car Name: {self.name}, Model: {self.model}")

c= Car("Toyota", "Corolla")
c.display()