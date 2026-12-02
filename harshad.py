n = int(input("Enter a number: "))
a = list(map(int, str(n)))
b = sum(a)
c = n // b
print("Harshad Number", c)
