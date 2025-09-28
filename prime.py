num=int(input("num: "))
i=2
f=0
while(i<=num//2):
    if(num%i==0):
        f=f+1
    i=i+1
if(f==0):
    print(num,"is prime")
else:
    print(num,"is not prime")