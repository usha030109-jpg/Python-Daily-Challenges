positive = 0
negative = 0
zero = 0

for i in range(5):
    n = int(input("Enter number: "))

    if n > 0:
        positive = positive + 1
    elif n < 0:
        negative = negative + 1
    else:
        zero = zero + 1

print("Positive count =", positive)
print("Negative count =", negative)
print("Zero count =", zero)