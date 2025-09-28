c=input("Enter a single character:")
if(len(c)==1):
    if(c in "aeiou" or c in "AEIOU"):
        print(c,"is a vowel")
    else:
        print(c,"is constant")
else:
    print("Invalid input")