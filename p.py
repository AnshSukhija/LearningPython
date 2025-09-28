knight_char="e"
knight_number=4
knight_c=input("Enter the char value of square of knight: ")
knight_i=int(input("Enter the char value of square of knight"))
num=ord(knight_char)
flag=0
flag1=0
if(knight_c==chr(num+1)or knight_c==chr(num-1) or knight_c==chr(num+2) or knight_c==chr(num-2)):
    flag=True
else:
    flag=False
if(knight_i==knight_number+2 or knight_i==knight_number-2 or knight_i==knight_number+1   or knight_i==knight_number-1):
    flag1=True
else:
    flag1=False
if flag==flag1:
    print("the value is possible")
else:
    print("the value is not possible")
 
