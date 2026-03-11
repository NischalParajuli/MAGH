
# Return : Ends the function and return the value from function to the line where it is called 

#Local varable is defined inside the function and it can be only inside the function 

# global variable can be used anywhere

a = 10
b = 1


def add(num1, num2):
    c = num1 + num2
    return c


sum = add(a, b)
print(sum*3)


