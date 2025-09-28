num=int(input("Enter a number:"))
onum=num
rev_num=0
count=0
sum=0
while(num>0):
    d=num%10
    rev_num = rev_num *10 + d
    num=num//10
    count=count+1
    sum=sum+d
print("reverse of the number is:", rev_num)
print("number of digits=",count)
print("sum of digits=",sum)
if(rev_num==onum):
    print(onum,"is palindrome")
else:
    print(onum,"is not a palindrome")
