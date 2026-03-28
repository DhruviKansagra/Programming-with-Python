#Write a Python program to check if the number provided by the user is an Armstrong number. 

num = int(input("Enter number: "))

sum = 0
for digit in str(num):
    sum += int(digit) ** 3

if num == sum:
    print("Armstrong number")
else:
    print("Not Armstrong number")