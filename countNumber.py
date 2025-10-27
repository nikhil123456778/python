num=int(input("enter the number:"))
if(num<0):
    print("invalid input")
count=0
while(num>0):
    digit=num%10
    count+=1        
    num=num//10
print(f"the number of digits in the given number is {count}")
