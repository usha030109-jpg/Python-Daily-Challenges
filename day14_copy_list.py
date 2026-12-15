numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

new_list = []

for x in numbers:
    new_list.append(x)

print("Original list =", numbers)
print("Copied list =", new_list)