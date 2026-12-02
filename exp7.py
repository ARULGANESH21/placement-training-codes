r=input("Reg.No:")
n=input("Name:")
d=input("Department")
a=[]
for i in range (5):
    a.append(int(input("Enter the Mark:")))
tot=sum(a)
avg=tot/5   
print("***Student Details***")
print("Register Number:",r)
print("Name:",n)
print("Department:",d)
print("Total marks:",tot)
print("Average:",avg)
