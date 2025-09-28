n=int(input("Enter the terms you want : "))
i=0
j=1
k=i+j
count=2
print(i,j,end=" ")
while(count<n):
    k=i+j
    i=j
    j=k
    print(k,end=" ")
    count+=1
    