a=int(input("Enter 1st number here:"))
b=int(input("Enter 2nd number here:"))
c=int(input("Enter 3rd number here:"))
if(a>b and a>c):
    max=a
elif(b>a and b>c):
    max=b
else:
    max=c
if(a<b and a<c):
    min=a
elif(b<a and b<c):
    min=b
else:
    min=c
mid=(a+b+c)-(max+min)
print("max=",max)
print("mid=",mid)
print("min=",min)
