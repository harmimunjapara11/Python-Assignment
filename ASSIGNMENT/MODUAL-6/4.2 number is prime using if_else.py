# Write a Python program to check if a number is prime using if_else.

for num in range(3,100):
    temp = 0
    for i in range(2,num):
        if num % i == 0:
            temp = 1
            print(f"{num} is not prime")
            break
    if temp == 0:
        print(f"{num} is prime")