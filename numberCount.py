num=int(input("enter the number:"))
count=0
while(num>0):
    digit=num%10
    num=num//10
    count+=1
print(f"the number of digits in the given number is {count}")