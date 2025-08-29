# Base class: Vehicle
class Vehicle:
    def move(self):
        print("The vehicle moves.")

# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("✈️ Flying through the clouds...")

# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print("🛥️ Sailing across the water...")

# Create instances
vehicles = [Car(), Plane(), Boat()]

# Demonstrate polymorphism
for vehicle in vehicles:
    vehicle.move()
