# This program filters a list of countries based on the total number 
# of medals they have won (gold, silver, and bronze). 

medals = [{"country":"Denmark","gold":2,"silver":4,"bronze":6},
{"country":"Finland","gold":5,"silver":0,"bronze":4},
{"country":"USA","gold":12,"silver":5,"bronze":11},
{"country":"Peru","gold":0,"silver":1,"bronze":7}]

filtered_medals = filter(lambda c: (c["gold"] + c["silver"] + c["bronze"]) >= 10, medals)
formatted_results = list(map(lambda c: f'{c["country"]}: {c["gold"]},{c["silver"]},{c["bronze"]}', filtered_medals))

print("COUNTRIES WITH AT LEAST 10 MEDALS")
for country in formatted_results:
    print(country)