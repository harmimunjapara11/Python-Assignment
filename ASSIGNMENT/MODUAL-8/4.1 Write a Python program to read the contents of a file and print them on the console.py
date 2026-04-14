# Write a Python program to read the contents of a file and print them on the console.

file = open("student.txt", "r")
data = file.read()

print("File :",data)

file.close()