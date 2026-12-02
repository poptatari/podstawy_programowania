# An array contains numbers from 1 to 20. 
# Write a program that calculates and displays 
# their third power.

numbers = []

for i in range(1,21):
    numbers.append(i)

third_power = list(map(lambda x: x ** 3, numbers))

print(third_power)