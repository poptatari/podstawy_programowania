# Program that calculates and displays the number 
# of letters in each word

text = 'I completely agree with you'

no_of_letters = list(map(lambda word: len(word), text.split()))

print(text)
print(f'No. of letters in words: {no_of_letters}')