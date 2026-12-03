n=int(input("Enter a Number:"))
if(n%3==0) and (n%5==0):
    print("Valid: Divisble by both 3 and 5")
elif(n%3==0):
    print("Only Divisible by 3")
elif(n%5==0):
    print("Only Divisible by 5")
else:
    print("Unsatisfied Number")
