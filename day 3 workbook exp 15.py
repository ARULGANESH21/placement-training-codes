def check(age,bf):
    if(5<age<=12):
        return(bf-(bf*0.5))
    elif(age>=60):
        return(bf-(bf*0.3))
    elif(5>age):
        return("Free")
    else:
        return(bf)
age=int(input("age:"))
cl=int(input("Class (1-sleeper, 2- AC, 3- First Class):"))
if(cl==1):
    print(check(age,200))
elif(cl==2):
    print(check(age,500))
elif(cl==3):
    print(check(age,1000))
else:
    print("Invalid")
