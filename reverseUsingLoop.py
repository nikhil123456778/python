num=int(input("enter the number you want to reverse:"))
if(num<0):
    print("invalid input")
num1=0
while(num>0):
    digit=num%10  
    print(digit)      
    num1=num1*10+digit  #0*10+3=3  3*10+2=32  32*10+1=321      
    num=num//10
print(f"the reverse of the given number is {num1}")           
        
    
   