#fibonacci sequence using recursion
def fibannaci(n):
    if n<=1:
        return n
    return fibannaci(n-1)+fibannaci(n-2)
print("The Fibanacci: ",fibannaci(6))

#Example of recursion with string reversal

def reverse_string(s):
    if len(s)==0:
        return s
    else:
        return(s[-1])+reverse_string(s[:-1])

result=reverse_string("ricky")
print(result)

#sum of numbers using recursion
def sum_numbers(n):
    if n==0:
        return 0
    return n+sum_numbers(n-1)

print("sum of numbers",sum_numbers(6))

#power of a number using recursion

def power(base,exp):
    if exp==0:
        return 1
    return base * power(base,exp-1)

print("power of number:",power(2,4))
    
#finf max element in list using recursion
def max_list(lst):
    if len(lst)==1:
        return lst[0]
    return max(lst[0],max_list(lst[1:]))


lst=[2,3,1,0,34,10]
print("mximum no is :",max_list(lst))
    
