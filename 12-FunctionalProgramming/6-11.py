# Write a program that displays students whose scores are between 50 and 70 points. 

test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}
]

filtered_students = list(filter(lambda student: 50 <= student["result"] <= 70, test_results))
formatted_results = list(map(lambda student: f'{student["name"]}: {student["result"]}', filtered_students))

for student in formatted_results:
    print(student)