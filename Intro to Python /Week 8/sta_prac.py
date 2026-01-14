#Static practice with planes
class Plane:
    def __init__(self, make, model, version, speed_knots):
        self.make = make
        self.model = model 
        self.version = version
        self.speed_knots = speed_knots
    #String return 
    def __str__(self):
        return f"{self.make} {self.model}{self.version}, {self.speed_knots}"
    #STATIC method: IS a utility tool that lives in the class
    #It doesn't take 'self' or 'cls' as the first arguement 
    @staticmethod
    def knots_to_mps(knots):
        return round(knots * 1.15078,2)
    def get_speed_in_mph(self):
        return self.knots_to_mps(self.speed_knots)

mph = Plane.knots_to_mps(600)
print(f"600 knots is {mph} mph")
print()
#Create a plane instance 
jet = Plane("Boeing", "747","-800", 524)
print(jet)
print(f"Speed in MPH: {jet.get_speed_in_mph()}")