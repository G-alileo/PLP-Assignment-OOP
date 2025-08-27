# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")

# Subclasses
class Car(Vehicle):
    def move(self):
        return "Driving on the road "

class Plane(Vehicle):
    def move(self):
        return "Flying in the sky "

class Boat(Vehicle):
    def move(self):
        return "Sailing on water "

class Bicycle(Vehicle):
    def move(self):
        return "Pedaling on the bike lane "

# Polymorphism in action
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for vehicle in vehicles:
    print(vehicle.move())
