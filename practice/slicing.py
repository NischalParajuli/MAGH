# slicing : get subset or multiple data
# Variable [start_index : end_index]
# a = ['a', 1, "2", 5, 3, 'abc', 'def']
# get 2 and 2
# print(a[1:3])
# print(a[2:4])
# print(a[0:6])

# print out the reverse
# variable[start_index : end_index + 1 : step]

# print(a[0:7:2])
# print(a[::2])


# hobbies = ["Football", "movies", "video games "]

# print("I like to play ", hobbies[0])
# print("I like to watch ", hobbies[1])
# print("I like to play ", hobbies[3])

# info = {
# "name": "Nischal",
# "age": 19,
# "hobbies": hobbies,}

# print(
#  f"My name is {info['name']} and I am {info['age']} years old and I like to play {info['hobbies'][0]}.")


tup = ("Football", "movies", "video games ")
list = list(tup)

list[1] = "data"
print(list)
