# #what is an object?
# #An object is a instance of a class
# # class Person:
# #     pass

# # obj = Person()
# # print(type(obj))

# # class Student:
# #     pass

# # a="Name"
# # print(a)
# # print(type(a))

# # class Human:
# #     pass
# # print (id(obj))

# # class FirstClass:
# #     a=92
# #     def funcone(self):
# #      print("I am from funct one")
# #     def functwo(self):
# #      print("I am from funct two")
# #     def functthree(self):
# #      print("I am from function three")

# # obj=FirstClass()
# # print(obj.a)
# # obj.funcone()
# # obj.functwo()
# # obj.functthree()

# #What is refference variable?
# #In Python, a reference variable is a variable
# #  that refers to an object stored in memory.
# #  In simple words, a variable name is like 
# # a label that points to an object.

# #Example
# class Student:
#     name="Arasi"
#     age=26

#     def display(self):
#         print(self.name)
#         print(self.age)\

    
    
    
# ajay=Student()
# arasi=ajay #arasi is refference  to the object ajay
# arasi.display()

# #Shallow copy and deep copy
# #Shallow Copy = 
# #Share You make a new outer object,
# #  but nested objects can still be shared.

# #Deep Copy = Separate

# #You make a new outer object 
# # and recursively copy its contents, 
# # so nested objects are separate, too.
# import copy
# class Student:
#     def __init__(self,name,subjects):
#         self.name=name
#         self.subjects=subjects

# s1=Student("Ravi",["python","java"])
# s2=copy.copy(s1)
# s2.name="Arasi"
# s2.subjects.append("SQL")

# #shallow copy -shares the nested objects
# print(s1.name)
# print(s1.subjects)

# print(s2.name)
# print(s2.subjects)

# # Deep Copy

# s3=Student("Mani",["English","Maths"])
# s4=copy.deepcopy(s3)

# #A deep copy creates a new object and a 
# # separate copy of its nested mutable objects.

# s4.name="DeepCopy"
# s4.subjects.append("Science")

# print(s3.name)
# print(s3.subjects)

# print(s4.name)
# print(s4.subjects)


class Student:
    def __init__(self,name):
        self.name=name
    #getter method

    def get_name(self):
        return self.name

    #setter method

    def set_age(self,age):
        self.age=age

    def display(self):
        print("name: ",self.name)
        print("age: ",self.age)

vamsi=Student("Vamshi")
        
print(vamsi.get_name())
vamsi.set_age(20)
vamsi.display()
print(vamsi.__dict__)
del vamsi.age
print(vamsi.__dict__)