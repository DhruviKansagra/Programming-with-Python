'''Write a program which will allow user to enter 10 numbers and display largest odd number from them. 
It will display appropriate message in case if no odd number is found. '''

largest = -1

for i in range(10):
    num = int(input("Enter number: "))

    if num % 2 != 0:   # check odd
        if num > largest:
            largest = num

if largest == -1:
    print("No odd number found")
else:
    print("Largest odd number is:", largest)