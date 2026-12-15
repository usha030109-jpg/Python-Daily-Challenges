numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

smallest = numbers[0]

for x in numbers:
    if x < smallest:
        smallest = x

print("Smallest number =", smallest)