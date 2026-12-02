import math
n = int(input("Enter a number: "))
b=int(n**0.5)
m= str(b)
a=str(n)
c=a[-1:]
if(m==c):
    print("Automorphic")
else:
    print("Not Automorphic")

