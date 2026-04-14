# Write a Python program to check if a person is eligible to donate blood using a nested if.

age = int(input("Enter Age"))

if age>18:
    weight = int(input("Enter ur weight"))
    if weight>55:
         print("You are able to donte blood")
    else:
         print("You are under weight")
else:
     print("You are minor")
