# An array contains numbers from 1 to 20. 
# Write a program that displays only numbers 
# divisible by 2 and 3 without remainder. 

numbers = []
for i in range(1,21):
    numbers.append(i)

divisible_numbers = list(filter(lambda x: x % 2 == 0 and x % 3 == 0, numbers))
print(divisible_numbers)
