# Write a program that displays the names of towns where positive temperatures were recorded. 

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

positive_cities = list(filter(lambda city: temperatures[city] > 0, temperatures))

print("Cities with positive temperatures:", " ".join(positive_cities))