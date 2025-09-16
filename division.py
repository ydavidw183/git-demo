#!/usr/bin/env python

n=int(input("Enter NUmerator: "))
d=int(input("Enter denominator: "))
print(n/d)
if d == 0:
    print("Error: Cannot divide by zero")
else:
    print("Result:", n / d)
