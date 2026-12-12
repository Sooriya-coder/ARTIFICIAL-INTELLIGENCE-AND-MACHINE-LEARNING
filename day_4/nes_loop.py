# Write a Python program that gets a number from the user and calculates the sum of all numbers from 1 to that number.

number = int(input("Enter the number :"))

for i in range(1,11):
   number = number + i
print("sum of all numbers:",number)   