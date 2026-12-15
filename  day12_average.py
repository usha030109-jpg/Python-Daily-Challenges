numbers = []
total = 0

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

for x in numbers:
    total = total + x

average = total / 5

print("Average =", average)