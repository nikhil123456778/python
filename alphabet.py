vowel="'a','e','i','o','u'"
consonant="'b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z'"
print("vowels are :",vowel)
print("consonants are :",consonant)
value=input("enter the alphabet:")
if(value in vowel):
    print(f"{value} is a vowel")
elif(value in consonant):
    print(f"{value} is a consonant")
else:
    print("invalid input")
# print("invalid input") --- IGNORE ---