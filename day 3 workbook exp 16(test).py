r=input("Reg No:")
n=input("Name:")
d=input("Department:")
c=input("College:")
e=input("E-Mail:")
m=input("Mobile:")

a=int(input("Maths Mark:"))
b=int(input("Science Mark:"))
c=int(input("Social Mark:"))
f=int(input("Tamil Mark:"))
g=int(input("English Mark:"))

total=a+b+c+f+g
avg=total/5

if(avg>=90):
    print("Grade A: Bio/Math ")
elif(avg>=80):
    print("Grade A: CS/Math ")
elif(avg>=70):
    print("Grade A: CA/Com ")
elif(avg>=50):
    print("Grade A: CA/History ")
else:
    print("Fail")
