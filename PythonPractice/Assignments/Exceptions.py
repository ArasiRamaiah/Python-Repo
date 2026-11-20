#ZeroDivisionError

# 

# try:
#     print(int("t"))
# except ValueError:
#     print("Invalid number format")
# except ZeroDivisionError:
#     print("Division by Zero Error")

# def add():
#     try:
#        a = int(input("Enter first number"))
#        b = int(input("Enter second number"))
#        print("Addition is ", a / b)   
#     except ValueError:
#         print("Invalid input, please enter numeric values.")
#     except ZeroDivisionError:
#         print("Division by zero error")

# add()

#Index out of range exception

# a=78
# try:
#     lst=[1,2,3]
#     print(lst[8])
# except IndexError:
#     print("Index out of range please check what you are trying o access")

#key not found error:

# try:
#     d={"a":1,
#        "b":2}
#     print(d["z"])
# except KeyError:
#     print("Key not found error")
# finally:
#     print("excecution completed")
  
#File Not found Error
# try:
#     #open("nonexistent.txt")

#     open("test.txt")
# except FileNotFoundError:
#     print("File Doesnot exist Please give the correct path ")

#ModuleNotFound Error

# import math
# try:
#     print(math.sqrt(1))
# except ValueError:
#     print("Math domain Error")
# except ModuleNotFoundError:
#     print("Module not found")


#try Else Finally
# try:
#     num = int(input("Enter a number: "))
#     result = 100 / num

# except ValueError:
#     print("Please enter a valid number!")

# except ZeroDivisionError:
#     print("You cannot divide by zero!")

# else:
#     print("Result:", result)

# finally:
#     print("Program execution completed.")

#Manually raised error

# try:
#     raise RuntimeError("Manually raised error")
# except RuntimeError as e:
#     print("Caught error:",e)

