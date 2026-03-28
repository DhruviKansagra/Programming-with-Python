#Write a program in python to swap two variables without using temporary variable. 

#user input
'''a=int(input("enter value of a:"))
b=int(input("enter value of b:"))'''

a = 10
b = 20

a, b = b, a

print("After swapping:")
print("a =", a)
print("b =", b)