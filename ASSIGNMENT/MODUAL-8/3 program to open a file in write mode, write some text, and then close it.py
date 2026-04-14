# Write a Python program to open a file in write mode, write some text, and then close it.

file = open("student.txt", "w")
file.write("I am student.")

file.close()

print("Data written to file successfully.")