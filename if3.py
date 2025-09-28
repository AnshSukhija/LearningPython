"""a=input("Enter str1 here : ")
b=input("Enter str2 here : ")
if(b in a):
    print(b,"is present in ",a)
else:
    print("not present")"""
a=input("Enter str1 here : ")
b=input("Enter a single character  here : ")
if(len(b)==1):
    if(b in a):
        print(b,"is present in ",a)
    else:
        print("not present")
else:
    print("Enter a valid input in place of",b)