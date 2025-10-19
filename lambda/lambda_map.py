#map function structure => map(function, sequence)
a = [1, 2, 3, 4, 5]
b = map(lambda x: x * 2, a)
print(list(b))

#the same results can be achieved using list comprehension
c = [x * 2 for x in a]
print(c)