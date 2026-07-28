text = input("Enter a string: ")

found = False

for index in range(len(text)):
    if text[index] == "i":
        print("i found at index", index)
        found = True

if not found:
    print("Character not found")