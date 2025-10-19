#filter functionn structure => filter(function, sequence)
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
b = filter(lambda x: x % 2 == 0, a)
print(list(b))

#the same results can be achieved using list comprehension
c = [x for x in a if x % 2 == 0]
print(c)