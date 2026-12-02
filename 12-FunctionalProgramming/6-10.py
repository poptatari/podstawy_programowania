# Write a program that creates a bar chart showing 
# temperatures recorded in cities.

import matplotlib.pyplot as plt

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

cities = list(map(lambda city: city, temperatures))
temps = list(map(lambda city: temperatures[city], temperatures))

plt.bar(cities, temps)
plt.title("Temperatures")
plt.xlabel("Cities")
plt.ylabel("Temperature in C")
plt.show()