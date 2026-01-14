""" Basics to python """
print("Comments are not executed")

#How to declare variables
name = "Vraj"
age = "19"
student_year = "Sophmore"

print(name ,age ,student_year)
#Declaring variables with annotations

name: str = "Vraj"
age: int = "19"
height: float = "5.11"
print(f"name: {name}, Age: {age}, Height: {height}")

# Arithmetic
a = 5
b = 9
print(b / a)    
print(b // a)   # integer division
print(b**a)     # exponent
print(b % a)    # the remainder
