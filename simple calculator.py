a=float(input("Enter 1st number here:"))
b=float(input("Enter 2nd number here:"))
o=input("Enter the operation you want to perform:+,-,*,/")
if(o=="+"):
    print("The sum is:",a+b)
elif(o=="-"):
    print("The difference is:",a-b)
elif(o=="*"):
    print("The product is:",a*b)
elif(o=="/"):
    print("The division is:",a/b)
else:
    print("Invalid operation")