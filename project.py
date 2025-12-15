import math
class circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)
    def perimeter(self):
        return (self.radius * 2) * math.pi
r = float(input("Enter the radius of the circle: "))
obj = circle(r)
print("Area of circle", obj.area(), "\nPerimeter of circle", obj.perimeter())