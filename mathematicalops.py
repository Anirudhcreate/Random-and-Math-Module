import math
n= float(input("Enter a number: "))
print("Floor and ceiling of" ,n, "is " + str(math.ceil(n)) + "," + str(math.floor(n)))

n1= int(input("Enter a positive number: "))
n2= int(input("Enter a negative number: "))

print("The copysign of the two numbers which you entered is, " + str(math.copysign(n1,n2)))

print("The absolute value of n2 is " + str(math.fabs(n2)))

n3= int(input("Enter another number: "))
n4= int(input("Enter another number: "))

print("The GCD of the above two numbers is " + str(math.gcd(n3,n4)))

