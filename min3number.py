a=int(input("Enter 1st number here:"))
b=int(input("Enter 2nd number here:"))
c=int(input("Enter 3rd number here:"))
if(a<b and a<c):
    print(a,"is smallest")
elif(b<a and b<c):
    print(b,"is smallest")
else:
    print(c,"is smallest")