n=int(input("Enter a Number:"))
if(n>0) and (n%2==0):
    print("Valid: Postive and Even")
elif(n<0):
    print("number is negative")
elif(n%2!=0):
    print("number is odd")
else:
    print("Invalid")
