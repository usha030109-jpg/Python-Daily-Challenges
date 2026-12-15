numbers = []
count = 0

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

for x in numbers:
    if x > 10:
        count = count + 1

print("Count =", count)