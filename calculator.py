num1=int(input("enter the first number:")) 
num2=int(input("enter the second number:"))
operation=input("enter the operation(+,-,*,/):")
if(operation=="+"):
    print(f"the addition of {num1} and {num2} is :{num1+num2}")
elif(operation=="-"):
    print(f"the subtraction of {num1} and {num2} is :{num1-num2}")
elif(operation=="*"): 
    print(f"the multiplication of {num1} and {num2} is :{num1*num2}")
elif(operation=="/"):
    print(f"the division of {num1} and {num2} is :{num1/num2}")
else:
    print("invalid input")