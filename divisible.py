value=int(input("enter the value:"))
if(value%5==0) and (value%11==0):
    print(f"{value} is divisible by 5 and 11")
elif(value%5==0) and (value%11!=0):
    print(f"{value} is divisible by 5 but not divisible by 11")
elif(value%5!=0) and (value%11==0):
    print(f"{value} is not divisible by 5 but divisible by 11")
else:
    print(f"{value} is not divisible by 5 and 11")