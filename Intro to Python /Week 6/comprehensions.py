#Create a function that returns a list of cubes for odd numbers in a given  range

def cube_of_odds(start, end):
    return [x**3 for x in range(start, end + 1) if x % 2 != 0]

print(cube_of_odds(1,10))


#Create a function that a list of uppercase words longer than 3 characters

def long_upper_words(words):
    return [word.upper() for word in words if len(word) > 3]


# Add eles???

words = ["Polytechnic", "COP", "oop", "VrAjShAh"]
print(long_upper_words(words))



#Return a dictionary mapping each word to its length
def word_length(words):
    return {word: len(word) for word in words}

print(word_length(words))