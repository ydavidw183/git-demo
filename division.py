#!/usr/bin/env python3 # update our shebang to python3

n=int(input("Enter NUmerator: "))
d=int(input("Enter denominator: "))
print(n/d)
if d == 0:
    print("Error: Cannot divide by zero")
else:
    print("Result:", n / d)
