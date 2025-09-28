def div(a,b):
    if(a<b):
        return 0
    else:
        return 1 +div(a-b,b)
n=int(input("n: "))
m=int(input("m: "))
print("division: ",div(n,m))
