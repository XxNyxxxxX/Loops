text = input("Enter a text to reverse: ")
reverse =""
for i in text:
    reverse = i + reverse
print("The reversed word is: ", reverse)