import math
a=int(input("Enter a:"))
b=int(input("Enter b:"))
c=int(input("Enter c:"))
d=b*b-4*a*c
e=d**(1/2)
x=(-b-e)/2*a
y=(-b+e)/2*a
print("roots are:",y,x)
