n = (input("Enter the date (DD-MM-YYYY): "))
a=n[6:]
c=n[3:5]
e=n[:2]
y=int(a)
m=int(c)
d=int(e)
if(y%4!=0):
    if(1<=m<=12) and (1<=d<=31):
        if("04","06","09","11" in c) and (d < 31):
            print("Valid date")
        elif("02"  in c) and (d<29):
            print("Valid date")
        else:
            print("Invalid date")
    else:
        print("Invalid date")
else:
    if(1<=m<=12) and (1<=d<=31):
        if("04","06","09","11" in c) and (d < 31):
            print("Valid date")
        elif("02" in c) and (d<30):
            print("Valid date")
        else:
            print("Invalid date")
    else:
        print("Invalid date")
            
