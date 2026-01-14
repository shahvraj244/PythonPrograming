# int built-in function (BIF)
print(int(54.3))        # → 54
print(int("100", 8))    # → 64
print(int("1000", 2))   # → 8
print(int("A", 16))     # → 10

# bool BIF
# True False
print(bool(True))       # → True
print(bool(1))          # → True
print(bool(0))          # → False

# Logical Operators (not, and, or)
print(bool(True or 0))  # → True
print(bool(True and 0)) # → False
print(bool(not 0))      # → True

# floats
n = 0.1
print(n + n + n)        # → 0.30000000000000004 (floating-point rounding)

# decimal
from decimal import Decimal
d = Decimal("0.1") + Decimal("0.1") + Decimal("0.1")
print(d)                # → 0.3 (exact decimal math)

# string methods
name = "Vraj Shah"
print(name.title())     # → Vraj Shah
print(name.upper())     # → VRAJ SHAH
print(name.lower())     # → vraj shah

# dir BIF
print(dir(str))         # list of str methods
print(dir(int))         # list of int methods

# help BIF
help(str.strip)         # shows documentation for str.strip

# strip method
text = "        Hello          "
print("'" + text.strip() + "'")  # → 'Hello'

# replace
msg = "I love Java"
print(msg.replace("Java", "Python"))  # → I love Python

# Concatenate and repeat
s1 = "Hello"
s2 = "World"
s3 = s1 + " " + s2
s4 = s3 * 10
print(s1)      # → Hello
print(s2)      # → World
print(s3)      # → Hello World
print(s4)      # → Hello World repeated 10 times

# f string
n = 25
fruit = "orange"
box = f"{n} {fruit}s"
print(box)     # → 25 oranges

# combine f-string
first = "Vraj"
last = "Shah"
full = f"{first} {last}"
print(full.title())     # → Vraj Shah
