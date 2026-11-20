# lst_num=[12,14,16,87,19,20,38,10,21]
# lst_even=list(filter(lambda i:i%2 ==0,lst_num))
# lst_odd=list(filter(lambda i: i % 2 != 0,lst_num))
# print("even numbers from list:=",lst_even)
# print("add numbers from list:=",lst_odd)

#Class:14
#Dictionary comprehenstion


# sQuare={x:x**2 for x in range(5)}
# print(sQuare)

# #with a condition

# even={x:x**2 for x in range(10) if x%2==0}
# print(even)

#Generator function

# def read_file(filename):
#     with open(filename,"r") as file:
#         for line in file:
#             yield line

# for line in read_file(
#     r"C:\FDE\FDE Practice\SixAMFDE\PythonPractice\Assignments\test.txt"
# ):
#     print(line)

    #exception handling

    #ZeroDivisionError
try:
        
        print(10/0)
except ZeroDivisionError:
        print("Number diveded by zero error")

#input value error
try:
        age=int(input("enter the age"))
except ValueError:
        print("Please enter a number")

        
#File Not found error
try:
        file=open("data.txt")
except FileNotFoundError:
        print("The file doesnot exists.")
       

#else and finally

try:
        number=int(input("Enter a number:"))
except ValueError:
        print("Invalid number")
else:
        print("You entered:",number)
finally:
        print("This will always excute")