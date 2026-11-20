class Sample:
    def __init__(self, color):
        self.color = color

    @classmethod
    def change_color(cls, car_instance, newcolor):
        car_instance.color = newcolor
        return f"Car color changed to {car_instance.color}"


obj = Sample("blue")
print(obj.color)
print(Sample.change_color(obj, "orange"))
#static Methods in classes in Python
#A static method is a method that does not receive an implicit first argument (neither self nor cls).
# It behaves like a regular function but belongs to the class's namespace.

class MathOperations:
    @staticmethod
    def add(a,b):
        return a+b
    @staticmethod
    def multiply(a,b):
        return a*b
# Call static methods using the class name
print(MathOperations.add(5,3)) 
