units=float(input("Enter the number of units consumed:"))
if(units<0):
    print("Invalid input. Units cannot be negative.")
else:
 #Initializethebillamount
    bill=0
    if(units<=100):
        bill=units*0.5
    elif(units<=200):
        bill=(100*0.5)+((units-100)*0.75)
    else:
        bill=(100*0.5)+(100*0.75)+((units-200)*1)
 # Print thetotalbill
print(f"The total electricity bill is:${bill:.2f}")