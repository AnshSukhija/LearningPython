def div(a,b):
    if( b==1 ):
        return a
    else:
        return a-div(a,b-1)
n=int(input("n: "))
m=int(input("m: "))
print("modulus",div(n,m))
