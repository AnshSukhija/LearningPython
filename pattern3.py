n= int(input("enter the value : "))
i=1
j=1
while(i<=n):
    while(j<=i):
        if(j%2==0):
       
            print("*",end=" ")
        else:
            print(j,end=" ")
        j=j+1
    print()
    i=i+1