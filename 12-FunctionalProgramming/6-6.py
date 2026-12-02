# Write a program that determines and displays 
# a list of employees whose last names are given 
# in capital letters followed by first names,
# separated by commas. 

employees = [
    ("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
    ("Jackson", "Peter"), ("Johnson", "Rick"),
    ("Lewis", "Terry"), ("Clarke", "Robin")
]

# Transform the list using map() and a lambda function
formatted_employees = list(map(lambda emp: f"{emp[0].upper()}, {emp[1]}", employees))

# Display the final list
print("\n".join(formatted_employees))