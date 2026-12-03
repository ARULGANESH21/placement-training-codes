a=int(input("Number 1:"))
b=int(input("Number 2:"))
c=int(input("Number 3:"))
if(a<b):
    if(b>c):
        print(c,"Second largest")
    else:
        print(b,"Second largest")
else:
    if(a>c):
        print(c,"Second largest")
    else:
        print(a,"Second largest")
