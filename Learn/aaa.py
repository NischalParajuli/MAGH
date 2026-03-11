# create a car class: attributes -> brand, model, color,... : methods -> to get detail, to show detail
# create 3 object using car class

class car:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color

    def get_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Color:", self.color)


car1 = car("Toyota", "Camry", "Red")
car2 = car("Honda", "Civic", "Blue")
car3 = car("Ford", "Mustang", "Black")

car1.get_info()
print("\ncar 1 details")
car2.get_info()
print("\ncar 2 details")
car3.get_info()
print("\ncar 3 details")
