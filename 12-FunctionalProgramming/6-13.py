# This program creates a bar chart to visualize the number of medals 
# won by each country.

import matplotlib.pyplot as plt

medals = [{"country":"Denmark","gold":2,"silver":4,"bronze":6},
{"country":"Finland","gold":5,"silver":0,"bronze":4},
{"country":"USA","gold":12,"silver":5,"bronze":11},
{"country":"Peru","gold":0,"silver":1,"bronze":7}]

number_of_medals = list(map(lambda c: c["gold"] + c["silver"] + c["bronze"], medals))
countries = list(map(lambda c: c["country"], medals))

plt.bar(countries, number_of_medals)
plt.title("Number of Medals")
plt.xlabel("Countries")
plt.ylabel("Number of Medals")
plt.show()