#grade calculator
'''grade = int(input("Enter your current grade: "))

if grade >= 90:
    print("A")
elif grade >=80:
    print("B")
elif grade >=70:
    print("C")
elif grade >= 60:
    print("D")
elif grade < 60:
    print("You failed")'''



#Riding roller coster
age = int(input("Enter your age: "))
height = float(input("Enter your height"))

if age >= 15 and height >=5.2:
    print("You're eligible to ride the roller coster")
elif age >= 12 or height >= 5.0:
    print("You're eligible to ride the roller coster")
else:
    print("You're not eligible")

#HW Problem 
message = input("Enter a message: ")
if message.find == -1: 
    print("First Word: " + message)
    print("Last word: " + message)
else:
    print("First word: " + message[:message.find(" ")])
    print("Last Word: " + message[message.rfind(" "):].strip())



#HW Problem
'''Write a program that takes a string input containing only letters and spaces (no
punctuation marks) and prints the longest word(s) in the string. Words are sequences of
characters separated by one or more spaces.
If multiple words have the same maximum length, print each word on a new line in the
order they appear in the string.
If the input is empty or contains only spaces, print "No words found"'''

sentence = input("Enter a sentence: ")
if sentence.strip() == "":
    print("No words found")
else:
    words = sentence.split()
    max_length = max(len(word) for word in words)
    longest_words = [word for word in words if len(word) == max_length]
    for word in longest_words:
        print(word)
