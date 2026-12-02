dist = float(input('Enter distance in km: '))
hrs = int(input('Enter number of travel hours: '))
mins = int(input('Enter number of travel minutes: '))

avg_speed = lambda distance, hours, minutes: round(distance / (hours + minutes / 60), 2)

print(f'Average speed: {avg_speed(dist, hrs, mins)} km/h')