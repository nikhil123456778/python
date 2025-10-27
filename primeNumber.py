startingPOint=int(input("enter the starting point:"))
endingPoint=int(input("enter the ending point:"))
for num in range(startingPOint,endingPoint+1):
    if num>1:
        for i in range(2,num):
            if(num%i)==0:
                break
        else:
            print(num)

