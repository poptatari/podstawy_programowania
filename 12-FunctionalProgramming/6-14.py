# This program calculates the percentage of incorrectly filled bottles based on a given 
# tolerance level.

fillings = [508,500,512,499,492,511,503,476,501,509]
tolerance = 0.02

incorrect_fillings = list(filter(lambda x: abs(x - 500) > tolerance * 500, fillings))

print('Bottle capacity: 500ml')
print('Tolerance: 2%')
print(f'Filled bottles: {", ".join(list(map(lambda x: str(x), fillings)))}')
print(f'Incorrectly filled: {round(len(incorrect_fillings)/len(fillings) * 100, 2)}%')