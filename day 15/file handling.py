# File Handling: create, write read, edit in file
# f = open('path_of_file', 'mode')
# f.close()

# Read data from file: (mode:r): the file in the given path must exist
f = open("C:/Users/Manju Tamang/Desktop/file1.txt.txt",'r')
a = f.read()
f.close()
print(a)

# write data in a file: mode: 'w': replace old data with new data
# creates the file if the file doesnot exist

f = open('file1.txt','w')
a = f.write("EDITING")
f.close()
print(a)

# Append mode:'a'
# new data are add at the end of old data
# creates the file if the file does not exist

f = open('file1.txt','a')
a = f.write("APPEND MODE")
f.close()
print(a)

# Accounting
