# create a class Rectangle, attributes -> length, breadth : methods -> perimeter, area
# create 3 objects using Rectangle class

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

    def area(self):
        return self.length * self.breadth


rect1 = Rectangle(5, 3)
rect2 = Rectangle(10, 4)
rect3 = Rectangle(7, 2)

print("Rectangle1")
print("Length:", rect1.length)
print("Breadth:", rect1.breadth)
print("Perimeter:", rect1.perimeter())
print("Area:", rect1.area())

print("\nRectangle2")
print("Length:", rect2.length)
print("Breadth:", rect2.breadth)
print("Perimeter:", rect2.perimeter())
print("Area:", rect2.area())

print("\nRectangle3")
print("Length:", rect3.length)
print("Breadth:", rect3.breadth)
print("Perimeter:", rect3.perimeter())
print("Area:", rect3.area())
