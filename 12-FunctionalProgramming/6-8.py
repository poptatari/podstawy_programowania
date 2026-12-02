# Write a program that calculates and displays student 
# scores that are equal to or greater than the following minimum number of points to pass the course:
# 70
# 40
# 30

scores = [37,51,44,23,78,92,39,84,83,51]

def min_pts(limit):
   return lambda pts: pts>=limit

for min in [70, 40, 30]:
   print(f'Min {min} pts: {list(filter(min_pts(min), scores))}')