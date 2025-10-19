#normal sorted funtion
points = [(1, 2), (4, 1), (5, -3), (10, 4), (2, 0)]
points_sorted = sorted(points)

print(points)
print(points_sorted)

#sorted function with lambda
points = [(1, 2), (4, 1), (5, -3), (10, 4), (2, 0)]
points_sorted_lambda = sorted(points, key=lambda x: x[1])
print(points)
print(points_sorted_lambda)