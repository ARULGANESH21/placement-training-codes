n = int(input("Enter the cost price: "))
m= int(input("Enter the selling price:"))
if(n<m):
    print("Profit: $",m-n)
elif(m<n):
    print("Loss: $",n-m)
else:
    print("No Profit and No Loss")

