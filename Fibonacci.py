num=int(input("enter the nth number:"))
a,b=0,1
count=0
if(num<=0):
    print("invalid input")
elif(num==1):
    print(a)
else:
    while(count<num):
        print(a)
        c=a+b
        a=b
        b=c
        count+=1