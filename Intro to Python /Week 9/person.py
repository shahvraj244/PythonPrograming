class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @property
    def age(self): #Getter method
        return self._age
    
    @age.setter
    def age(self, value): 
        if not isinstance(value,int):
            print("Incorrect type: Age should be int")
            self._age = 0
        elif value < 0:
            self._age = 0
            print("Negative Value: age should be positive int")
        else:
            self._age = value

#Usage
person = Person("Alice", 25)
print(person.age)
person.age = 30
print(person.age)

person.age = 5
person.age = "twenty"
    