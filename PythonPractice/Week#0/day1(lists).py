#What is List? -
'''
- Lists are ordered (maintain insertion order).
- Lists are mutable (you can modify them).
- Lists allow duplicate values.
- Lists can store different data types.
- Lists are created using square brackets [].

What is the difference between append and extend method?
'''


emp_list=['Arasi',30,35000,'Atlanta']
print(emp_list)
print(emp_list[0])
print(emp_list[0:4])
print(emp_list[::-1])
# print(emp_list.pop())
# print(emp_list.pop(2))
print(emp_list)
emp_list.remove(30)
print(emp_list)
emp_list.insert(1,'1001')
print(emp_list)
emp_list.append(100)
print(emp_list)
emp_list.extend([200,300,400])
print(emp_list)


'''
what is the difference between append and extend function ?
Difference between append() and extend() in Python
Both functions are used to add elements to a list, but they work differently.

1. append()
- Adds one item to the end of a list.
- If you add another list, it adds that entire list as a single nested element.
'''
fruits=["orange",'guva']
fruits.append(['Apple','grapes'])
print(fruits) #['orange', 'guva', ['Apple', 'grapes']]

'''
2. extend()
- Adds multiple elements to the end of a list.
- It takes an iterable and adds its elements individually.
'''
veg=['onion','okra']
veg.extend(['potatto','tomotto']) 
print(veg)#['onion', 'okra', 'potatto', 'tomotto']

