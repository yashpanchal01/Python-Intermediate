'''# key = lambda arguments:expressions

x, y = 2, 3
c = lambda x, y: 2*x + y # one liner quick function 
print(c(x, y))



a = [(1, 3), (2, 8), (3,2)]
k = sorted(a , key= lambda x: x[1]) # it has to be 'key=' 
print(k)



def function_to_sort(x):
    return x[1]

k = sorted(a , key= function_to_sort) # pass a funtion instead to 'key='
print(k)



a = [(1, 3), (2, 8), (3,2)]
k = sorted(a , key= lambda x: x[1] + x[0]) # it has to be 'key=' 
print(k)


'''


# Map function: 
# map(func, seq) # func can be lambda or any function, seq can be list, tuple, dictionary ? 

A = [1, 2, 3, 4, 5]
b = {"yash": 2, 
     "Panchal": 4}

l = map(lambda x: x+1, b.values())
print(list(l))


