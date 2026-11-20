class Parent:
    a=90
    def funct1(self):
      print("this is a function from Parent") 

class Child(Parent):
   c=90
   def funct2(self):
      print("This is a child funct")

obj1=Parent()
obj1.funct1()  
obj2=Child()
obj2.funct2()

#Is A Relationshilp
#Inheritance: one class is a type of another

class Animal:
   def eat(self):
      print("I can eat")
class Dog(Animal):
   def bark(self):
      print("I can bark")

dog=Dog()
dog.eat()
dog.bark()

#Has A Relationship

class Engine:
   def start(self):
      print("Engine started")

class Car:
   def __init__(self):
      self.engine=Engine()
   def start_car(self):
      self.engine.start()

car=Car()
car.start_car()


# Diamond Problem Example
class X:
    def func(self):
        print("Function from class X")

class Y(X):
    def func(self):
        print("Function from class Y")

class Z(X):
   
     def func(self):
        print("Function from class Z")
class W(Y,Z):
   pass
   




# Create object of W and call func 
obj_w = W()
obj_w.func()  # Shows MRO: Y -> Z -> X



# Show MRO
print("MRO for class W: ", W.__mro__)
#print("MRO for class W: ", obj_w.__mro__)

obj_w.func()  # Output: Function from class Y
# MRO: Method Resolution Order
# In case of multiple inheritance, Python follows the C3 linearization algorithm to determine the method
# resolution order. You can view the MRO of a class using the __mro__ attribute or the mro() method.
# In the diamond problem example, the MRO for class W is W -> Y -> Z

#MUTIPLE iNHERITENCE -Child inherits from multiple parents
class Flyer:
   def fly(self):
      return "Flying in the Sky"
class swimmer:
   def swim(self):
      return "Swimmimg in water"
class Duck(Flyer,swimmer):
   def duck(self):
      return "Quak! Quak"

duck=Duck();
print(duck.fly())
print(duck.swim())
print(duck.duck())

print(Duck.mro())