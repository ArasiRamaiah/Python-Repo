# num=[3,4,5,6,9,8]
# for i in num:
#     if(i==5):
#         print(i)
#         break
# else:
#     print(i)
#     print("loop completed")

# fruit="mango"
# thing="bat" 
# print('g' in fruit)
# print('B' in thing)

# rows=5
# for temp in range(rows):
#     print("*" * temp)
# *
# **
# ***
# ****

# rows=5
# for i in range(1,rows+1):
#     print(' '*(rows-i)+'*'*i)

#     *
#    **
#   ***
#  ****
# *****

# rows=5
# for i in range(1,rows+1):
#     print(' '*(rows-i)+'*'*(2*i-1))

#Class-11
# 20

# press=1
# primelist=[]
# while press:
#     num=int(input("Enter the number to check: "))
#     for i in range(2,num):
#         if num%i==0:
#             break
#     else:
#         primelist.append(num)

#     choice=int(input("Enter 1 to continue:"))
#     press=choice

# print("The prime numbers are:")

# print(primelist)
    
# def funout():
#     a=10
#     def funin():
#         b=10
#         print(a)
#     print(b)


#class 12

#Dict {key:value}:Unordered (no indexin) keys Immutable,values mutable
#keys cannot be duplicated
emp_dict={'id':1001,'name':"Amit shaw",'salary':30000,'rating':4.5,'projects':['p','p2','p3']}
#accessing dict
print(emp_dict['name'])
print(emp_dict['salary'])
print(emp_dict)
#adding new key value
emp_dict['city']="Mumbai"
print(emp_dict)

# dictionary methods
print(emp_dict.keys())
print(emp_dict.values())
print(emp_dict.items())
emp_dict.update({'c': 3})

print(10*'*')
#Removing keys
emp_dict.pop('rating')
print(emp_dict)

'''
fromkeys() function in Python Dictionary

fromkeys() creates a new dictionary from
a group of keys and assigns the same specified
value to each key. If no value is provided,
the default value is None..'''

subjects=['english','maths','tamil']
#dict.fromkeys(keys, value)
result=dict.fromkeys(subjects)
print(result)
result=dict.fromkeys(subjects,0)
print(result)
result=dict.fromkeys("ABC",10)
print(result)

#another way to create dictionary
dict1= dict([('a', 1), ('b', 2)])
print(dict1)
# class 13
dict1.pop('a')
#dict1.pop() #Type error expects atleast 1 argument
print(dict1)
dict4=dict(zip(['a','b'],[1,2]))
print(dict4)

dict5={x:x**2 for x in range(5)}

print(dict5)

# same process without dictionary comprehenstion
dict6={}
for x in range(5):
    dict6[x]=x**2
    print(dict6)

#Without using sum function add the numbers.
list_num=[10,10,10,10]
sum=0
for i in list_num:
    sum+=i

print("sum of of numbers:=",sum)
