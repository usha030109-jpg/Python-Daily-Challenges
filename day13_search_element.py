numbers = []

for i in range(5):
    n = int(input("Enter number: "))
    numbers.append(n)

search = int(input("Enter number to search: "))

if search in numbers:
    print("Element Found")
else:
    print("Element Not Found")