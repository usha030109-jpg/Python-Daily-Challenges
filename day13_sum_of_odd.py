numbers = []
total = 0

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

for x in numbers:
    if x % 2 != 0:
        total = total + x

print("Sum of odd numbers =", total)