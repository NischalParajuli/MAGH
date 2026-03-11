# oop : object oriented programming


# class : class is a blueprint for creating objects. It defines a set of attributes and methods that the objects created from the class will have.


# object : object is an instance of a class. It is created from a class and has the attributes and methods defined in the class.

# class class_name:
#     # attributes
#     # methods


# a = class_name() # creating an object of the class

# class student:
#     name = "John"  # name ,grade and address are attributes of the class student
#     grade = "3"
#     address = "123 Main St"

#     def get_info(self, name, grade, address):  # function defined inside a class is called method .. get_info is a method of the class student .. parameters of the method are name, grade and address.. self conneCts the method to the object of the class student

#         self.name = name
#         self.grade = grade
#         self.address = address


# john = student()  # creating an object of the class student
# john.get_info("JOHN", "3", "123 Main St")  # calling the method get
# print(john.name)
# print(john.grade)


# sita = student()
# sita.get_info("sita", "4", "456 Main St")
# print(sita.name)
# print(sita.grade)
# print(sita.address)


# class office:
#     name = "ABC Company"
#     location = "KTM"

#     def get_info(self, name, location):
#         self.name = name
#         self.location = location


# Constructor : It executes automatically when an object is created . It is used to initialize the attributes of the class. it is defined by using __init__ method.


# self : Self is a reference to thr current instance of the class ,a and it is used to access the variables that belongs to tjhe class

# -----------------------------------------------------
# def __init__(self): #  Default Constructor
#     pass

class student:
    college_name = "ABC College"
    name = "anonymous"  # class attribute

    def __init__(self, name, marks):  # Parameterized Constructor
        self.marks = marks
        self.name = name  # obj attribute > class attribute


s1 = student("Krishna", 97)
print(s1.name)
print(s1.marks)

s2 = student("Radha", 99)
print(s2.name)
print(s2.marks)

print(student.college_name)


# All the stored datas or variables in the class are called attributes and all the functions defined in the class are called methods.
