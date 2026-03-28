#Write a Python Program to Convert Celsius to Fahrenheit and vice –a-versa.


def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice (1/2): "))

if choice == 1:
    c = float(input("Enter temperature in Celsius: "))
    f = celsius_to_fahrenheit(c)
    print("Temperature in Fahrenheit:", f)

elif choice == 2:
    f = float(input("Enter temperature in Fahrenheit: "))
    c = fahrenheit_to_celsius(f)
    print("Temperature in Celsius:", c)

else:
    print("Invalid choice")