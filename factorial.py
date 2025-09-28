n = int(input("Enter any number: "))
i = 1

while i <= n:
    j = i
    f = 1
    while j >= 1:
        f = f * j
        j -= 1
    print("Factorial of ",i, "is", f)
    i += 1
