# Write a Python program to merge two lists into one dictionary using a loop

keys = ["name", "age", "city", "course"]
values = ["Harmi", 21, "Ahmedabad", "Computer Science"]

dict = {}

for i in range(len(keys)):
    dict[keys[i]] = values[i]

print("Merged Dictionary is :", dict)