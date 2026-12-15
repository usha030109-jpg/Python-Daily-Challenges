numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

numbers.sort()

print("Second largest number =", numbers[-2])