n = int(input("Enter the price: "))
if n >= 10000:
    total = n - (n * 0.20)
    print("Total amount:", total)
elif n >= 5000:
    total = n - (n * 0.10)
    print("Total amount:", total)
else:
    print("No discount. Total amount:", n)
