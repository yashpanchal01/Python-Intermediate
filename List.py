# mylist.sort() --> sorts the original list
# new_list = sorted(mylist) --> sorts and creates New.

# Difference pop(), remove(), insert(), append(), clear()
# Reverse elements through slicing ==> mylist[::-1], mylist[start:end:steps]
# Copy list by newlist = mylist[:], newlist = list(list_org), newlist = list_org.copy(), newlist = list_org-->same memory address so doesnt actually create a copy!

# list comprehensions: 
mylist = [1, 2, 3, 4, 5]
b = [x*x for x in mylist]

print(b)