class Fractions:
    def __init__(self, numerator=0, denominator=1):
        if denominator == 0:
            print("Incorrect Input: Denominator cannot be zero. Setting to 1.")
            denominator = 1
        
        divisor = self.gcd(abs(numerator), abs(denominator))
        self._numerator = numerator // divisor
        self._denominator = denominator // divisor

    @property
    def numerator(self):
        return self._numerator

    @numerator.setter
    def numerator(self, value):
        self._numerator = value
 
    @property
    def denominator(self):
        return self._denominator
    
    @denominator.setter
    def denominator(self, value):
        if value == 0:
            print("Incorrect Input: Denominator cannot be zero. Setting to 1.")
            self._denominator = 1
        else:
            self._denominator = value
    
    def __str__(self):
        return f"{self.numerator}/{self.denominator}"
    
    # Multiply
    def __mul__(self, other):
        return Fractions(self.numerator * other.numerator, self.denominator * other.denominator)

    # Subtract
    def __sub__(self, other):
        n = self.numerator * other.denominator - other.numerator * self.denominator
        d = self.denominator * other.denominator
        return Fractions(n, d)
    
    # Less than
    def __lt__(self, other):
        return self.numerator * other.denominator < other.numerator * self.denominator
    
    def __add__(self,other):
        n = self.numerator * other.denominator + other.numerator * self.denominator
        d = self.denominator * other.denominator
        return Fractions(n,d)

    @staticmethod
    def gcd(n, d):
        while d != 0:
            n, d = d, n % d
        return n


f1 = Fractions(2, 3)
print(f1.denominator)
print(f1.numerator)
print(f1)

f1.numerator = 7
print(f1)

f2 = Fractions(4, 9)

print(f"{f1} * {f2} = {f1 * f2}")
print(f"{f1} < {f2} ? {f1 < f2}")
print(f"{f1} - {f2} = {f1 - f2}")
print(f"{f1} + {f2} = {f1 + f2}")
