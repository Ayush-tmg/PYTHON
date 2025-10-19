#reduction function structure => reduce(function, sequence)
from functools import reduce

a = [1, 2, 3, 4, 5]
a_product = reduce(lambda x,y: x * y, a)
print(a_product)