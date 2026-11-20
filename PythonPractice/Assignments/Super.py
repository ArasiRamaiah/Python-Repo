class Parent:
    def add(self):
        print("Parent class")
class Child(Parent):
    def __init__(self):
        print("Child Constructor")
    def add(self):
     super()
     print("Child class")

class other(Child):
     def add(self):
        super()
        print("Other class")
     
ob=other()
ob.add()
ch=Child()
ch.add()

# Calling Parent Method

class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        super().sound()  # Calls the Animal method
        print("Dog says Woof")


dog = Dog()
dog.sound()

class Sample:
    a=23
    def __init__(self):
        print("Sample constructor")
    def add(self):
        print("Add funct for Sample")

class ABC(Sample):
    a=90
    def __init__(self):
        super().__init__() #Sample Constructor
        print("ABC constructor")

    def add(self):
            
        super().add()
        print("Add funct for ABC")

obj=ABC()
obj.add()
