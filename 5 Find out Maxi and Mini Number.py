'''Write a program in python to find out maximum and minimum number 
out of three user entered number. '''

# Taking input from user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

# Finding maximum and minimum
maximum = max(a, b, c)
minimum = min(a, b, c)

# Display result
print("Maximum number is:", maximum)
print("Minimum number is:", minimum)