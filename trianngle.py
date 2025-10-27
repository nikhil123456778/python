side1=int(input("enter the first side:"))
side2=int(input("enter the second side:"))
side3=int(input("enter the third side:"))
if(side1+side2>side3) and (side2+side3>side1) and (side1+side3>side2):
    print("the triangle is valid"  )
    if(side1==side2) and (side2==side3):
        print("the triangle is equilateral")
    elif(side1==side2) or (side2==side3) or (side1==side3):
        print("the triangle is isosceles")      
    elif(side1!=side2) and (side2!=side3) and (side1!=side3):
        print("the triangle is scalene")  
    elif(side1**2==side2**2+side3**2) or (side2**2==side1**2+side3**2) or (side3**2==side1**2+side2**2):
        print("the triangle is right angled")  
else:
    print("the triangle is not valid")