# Write a Python program to write multiple strings into a file.
 
with open("data.txt","w") as file:
    file.write("I am student.")
    file.write("\n My city name is ahemadabad.")
    file.write("\n I am 22 years old.")


print("Data written into file successfully.")