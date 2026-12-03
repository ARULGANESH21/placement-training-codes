a=int(input("Angle 1:"))
b=int(input("Angle 2:"))
c=int(input("Angle 3:"))
d= a+b+c
if(d==180) and (a>0) and (b>0) and (c>0):
    print("Valid Triangle")
else:
    print("Invalid Triangle")
