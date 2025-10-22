import timeit # --> timeit.timeit ==> outputs time taken for execution 
import sys # --> sys.getsizeof ==> outputs size


from collections import Counter # --> 
 
a = "aaaaaabbbbccc"
my_counter = Counter(a) # --> OUTPUTS: Counter[{('a', 6)('b', 4)('c', 3)}]
my_counter.values() # --> Outputs: Only values 
my_counter.keys() # --> Outputs: dict_keys(['a', 'b', 'c'])
my_counter.most_common(1) # --> 1 MEANING MOST COMMON, 2 MEANING MOST COMMON AND SECOND MOST COMMON....
my_counter.most_common(1)[0][0] # --> Outputs: [('a', 6)] ==> the most common element only. (2)[1][0] for second most, and (2)[1][1] for second most's number of occurances.




from collections import namedtuple # -->
Point = namedtuple('point', 'x,y,z')
pt = Point(1, -4, 5)
print(pt.x, pt.y, pt.z) # --> output: 1 -4


from collections import OrderedDict # --> 

Ordered_dict = OrderedDict()
# or 
Ordered_dict = {}

Ordered_dict['b'] = 2
Ordered_dict['a'] = 1
Ordered_dict['c'] = 3

print(Ordered_dict) # --> Output: ([('b', 2), ('a', 1), ('c', 3)])


from collections import defaultdict 


from collections import deque # --> insert elements from both sides
d = deque()

d.append(1)
d.append(2)
d.appendleft(3)
d.pop(3)
d.popleft(3)
d.clear()

print(d)