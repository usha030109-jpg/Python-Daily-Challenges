numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

total = 0

for x in numbers:
    total = total + x

print("Sum =", total)