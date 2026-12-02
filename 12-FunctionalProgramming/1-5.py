def avg_speed(distance,hours,minutes):
    hours += minutes / 60
    return round(distance / hours, 2)

dist = float(input('Enter distance in km: '))
hrs = int(input('Enter number of travel hours: '))
mins = int(input('Enter number of travel minutes: '))

print(f'Average speed: {avg_speed(dist, hrs, mins)} km/h')