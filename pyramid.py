size =int(input("enter the size of pyramid:"))
for i in range(size):
    for j in range(i+1):
        print("*",end=" ")
    print()