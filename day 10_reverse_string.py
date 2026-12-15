text = input("Enter a word: ")
reverse = ""
for ch in text:
    reverse = ch + reverse
print("Reverse =", reverse)