# File handling : programitically file handle (CREATE,EDIT,DELETE,UPDATE,READ)

# read
# f = open('info.txt', 'r')
# a = f.read()
# f.close()
# print(a)

# write(w): File exists and if it has data then it overwrites previous data and if no file it creates one and adds the data
# f = open('lnga.txt', 'w')
# f.write("hello")
# f.close()

# append(a) : file exists then append or add new data at the end,if file doesnot exists then it makes a new file and adds the new data 
f = open("lng.txt", 'a')
f.write("Hello")
f.close
