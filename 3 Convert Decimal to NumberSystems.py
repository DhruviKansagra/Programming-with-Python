#Write a Python Program to Convert Decimal to Binary, Octal and Hexadecimal 

# Input decimal number
num = int(input("Enter a decimal number: "))

# Convert to different number systems
binary = bin(num)
octal = oct(num)
hexa = hex(num)

# Display results
print("Binary:", binary)
print("Octal:", octal)
print("Hexadecimal:", hexa)