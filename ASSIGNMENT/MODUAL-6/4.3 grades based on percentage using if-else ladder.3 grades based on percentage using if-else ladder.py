# Write a Python program to calculate grades based on percentage using if-else ladder.

marks = int(input("Enter marks :"))

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")
