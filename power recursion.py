def pow(a,b):
    if(b==0):
        return 1
    else:
        return a * pow(a,b-1)
n=int(input("n: "))
m=int(input("m: "))
print(pow(n,m))