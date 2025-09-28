def mul(a,b):
    if( b==1 ):
        return a
    else:
        return a+mul(a,b-1)
n=int(input("n: "))
m=int(input("m: "))
print("multiplication: ",mul(n,m))
