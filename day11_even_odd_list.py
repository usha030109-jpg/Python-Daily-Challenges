numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

even = 0
odd = 0

for x in numbers:
    if x % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

print("Even count =", even)
print("Odd count =", odd)