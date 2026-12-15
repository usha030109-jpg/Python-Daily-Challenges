numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

numbers.sort()

print("Second smallest =", numbers[1])