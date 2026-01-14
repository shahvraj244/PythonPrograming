class Cars:
    total_cars = 0

    def __init__(self, make, model, trim, year):
        self.make = make 
        self.model = model 
        self.trim = trim
        self.year = year 
        Cars.total_cars +=1 #Every time a car is made it adds up 

    #Class Method 
    @classmethod
    def reset_total_cars(cls):
        """Resets the total car to 0 """
        cls.total_cars = 0
    #Class method to create a new instance of Cars from a dict
    @classmethod
    def car_dict(cls, data: dict):
        return cls(data["make"], data["model"], data["trim"], data["year"])
    #Method for a user friendly string representation 
    def __str__(self):
        return f"{self.make} {self.model} {self.trim} {self.year}"
    

# Create a Cars instance normally
car1 = Cars("Hyundai", "Elantra", "SE", 2021)
#Create another Cars instance using class Method 
data = {"make": "Toyota", "model": "4-runner", "trim":"TRD-PRO", "year": 2025}
car2 = Cars.car_dict(data)


#Print the Cars using string 
print(car1)
print(car2)

