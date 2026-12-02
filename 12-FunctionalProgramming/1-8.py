initials = lambda name, surname: (name[0] + surname[0]).upper()

name = input('Enter your name: ')
surname = input('Enter your surname: ')

print(initials(name, surname))