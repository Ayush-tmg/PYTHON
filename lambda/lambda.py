#lambda argument: expression
square = lambda x:x * x
print(square(5))

#regular function
def square_func(x):
    return x * x

print(square_func(5))

#lambda can also have multiple arguments
add = lambda x, y: x + y
print(add(3, 4))