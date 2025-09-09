#shallow copy:it will create copies of object within same reference
import copy
a={'details':{'name':'uma','age':21,'course':'python'}}
x=copy.copy(a)
y=copy.copy(a)
x['details']['name']="varshi"
print(a)
print(x)
print(y)
#deepcopy:it will create copies from the objects with new reference
a={'details':{'name':'uma','age':21,'course':'python'}}
x=copy.deepcopy(a)
y=copy.deepcopy(a)
x['details']['name']="varshi"
print(a)
print(x)
print(y)
#write a program to sum all the numbers in this nested list without flattening. use recursion.
def sumofdigits(x):
    s = 0
    for val in x:
        if isinstance(val, list):
            s += sumofdigits(val)
        else:
            s += val
    return s

x = [1, 2, 3, [1, 2, 3], 4, 5, 6, [3, 4, 5, [2, 3, 4, [1, 2, 3]]]]
print(sumofdigits(x))

#fibonacci
def fibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(10))
