n = int(input("Enter number: "))
temp = n
total = 0
digits = len(str(n))

while n > 0:
    digit = n % 10
    total = total + digit ** digits
    n = n // 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")