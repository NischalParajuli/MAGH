# create a Animal class: attributes -> eyes, legs, ears, etc.: methods -> to get input the the user(like get-info in above program), sound, move, etc.
# create 3 object using different values
# use all the methods created in it
class Animal:

    # Constructor
    def __init__(self, eyes, legs, ears):
        self.eyes = eyes
        self.legs = legs
        self.ears = ears

    # Method
    def get_info(self):
        print("Animal Information:")
        print("Eyes:", self.eyes)
        print("Legs:", self.legs)
        print("Ears:", self.ears)

    # Method for sound
    def sound(self, sound_name):
        print("Sound:", sound_name)

    # Method for movement
    def move(self, movement_type):
        print("Movement:", movement_type)


# Creating 3 objects with different values
animal1 = Animal(2, 4, 2)
animal2 = Animal(2, 2, 2)
animal3 = Animal(1, 0, 0)

# Using all methods

print("Animal 1")
animal1.get_info()
animal1.sound("Bark")
animal1.move("Walk")

print("\nAnimal 2")
animal2.get_info()
animal2.sound("Chirp")
animal2.move("Fly")

print("\nAnimal 3")
animal3.get_info()
animal3.sound("Hiss")
animal3.move("Crawl")
