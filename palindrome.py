# name=input("enter the string:") 
# name1=name[::-1]
# if(name==name1):
#     print(f"{name} is a palindrome")
# else:
#     print(f"{name} is not a palindrome")
# # print("invalid input") --- IGNORE ---
# # i --- IGNORE ---  
# # --- IGNORE ---
# # --- IGNORE ---
num=int(input("enter the number:"))
rev=0
if(num<0):
    print("invalid input")
while(num>0):
    digit=num%10
    print(digit)
    rev=rev*10+digit        
    num=num//10
if(rev==num):
    print(f"{rev} is a palindrome")
else:
    print(f"{rev} is not a palindrome")
