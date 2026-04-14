# Write a Python program to find a specific string in the list using a simple for loop and if condition.

List = ["apple", "banana", "mango", "grapes", "orange"]

Fruit = input("Enter a fruit name: ")
find = False

for fruit in List:
    if(Fruit == fruit):
        find = True
        break

if find:
    print(f"{Fruit} is there in the List!!")

else:
    print(f"{Fruit} is not there in the List")