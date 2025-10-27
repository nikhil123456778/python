num=int(input("enter the number:"))
length=len(str(num))
num1=0
if(num<0):
    print("invalid input")
num_copy=num
while(num_copy>0):
    digit=num_copy%10
    print(digit)
    num1=num1+digit**length        
    num_copy=num_copy//10
if(num1==num):
    print(f"{num} is an armstrong number")
else:
    print(f"{num} is not an armstrong number") 