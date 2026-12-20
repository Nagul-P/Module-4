import math

radius = float(input("Enter the radius of the circle: "))

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print("Area of the circle:", area)

obj = cse()
obj.mech(radius)
