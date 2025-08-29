#Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).
class Car:
    def move(self):
        return "Driving 🚗"
class Plane:
    def move(self):
        return "Flying ✈️"

car = Car()
plane = Plane()

print(car.move())   # Driving 🚗
print(plane.move()) # Flying ✈️
