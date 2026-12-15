numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

unique = []

for x in numbers:
    if x not in unique:
        unique.append(x)

print("Original list =", numbers)
print("Unique list =", unique)