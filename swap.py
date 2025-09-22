a=int(input("enter the value of a:"))
b=int(input("enter the value of b:"))   
a=a+b
b=a-b   
a=a-b
print(f"addition of a and b is :{a} and "f"{b}")
print(f"the value of a is :{a:.2f} and b is :{b:.2f}")

d=int(input("enter the value of d:"))
if(d>=0):
    print("the number is positive")
elif(d<0):
    print("the number is negative")
else:
    print("the number is zero")