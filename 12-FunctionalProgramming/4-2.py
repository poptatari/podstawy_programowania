# Program that displays speed values higher 
# than the allowed speed. 

values = [48,47,54,50,42,68,39,46]

speed_to_high = list(filter(lambda speed: speed > 50, values))

print(f'Recorded values: {", ".join(map(str, values))}')
print(f'Speed to high: {", ".join(map(str, speed_to_high))}')