numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

largest = numbers[0]

for x in numbers:
    if x > largest:
        largest = x

print("Largest number =", largest)