#code for method overriding polymorphism 
# concept

class Parent:
    def show(self):
        print("Parent class method")

class Child(Parent):
    def show(self):
        print("Child class method")
# Calls the overridden method in Child class 
child = Child() 

# Output: Child class method
# Here, the show method is overridden in the Child class, demonstrating method overriding 
# polymorphism.
# In this case, the method that gets called is determined 
# at runtime based on the object type (Child), not the reference type (Parent).
# This is a runtime polymorphism example.

class Animal:
    pass
    # def speak(self):
    #     print("Animal speaks")
class Dog(Animal):
    def speak(self):
        print("Dog barks")  
class Cat(Animal):
    pass
    def speak(self):
         
         print("Cat meows")

# obj_animal = Animal()
# obj_dog = Dog() 
# obj_cat = Cat()

#obj_animal.speak() #Animal speaks
#obj_dog.speak()    #Dog barks
#obj_cat.speak()    #Cat meows
# In case child object doesn't have 
#specific method it will call the parent method
#AttributeError: 'Cat' object has no attribute'speak'
#In Python 3, object is the common base 
# class for user-defined classes and most built-in classes.

# When you create a class without 
# specifying a parent, Python automatically
# makes it inherit from object:
#object is its ancestor. object itself has no parent class.

class Parent:
    def greet(self):
        print("Hello from Parent")

class child(Parent):
    pass
    # def greet(self):
    #     print("Hello from Child")
objc=child()
oP=Parent()
objc.greet()
oP.greet()

