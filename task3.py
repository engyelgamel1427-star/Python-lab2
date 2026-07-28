words = input("Enter words separated by spaces: ").split()

longest = []

max_length = len(words[0])

for word in words:
    if len(word) > max_length:
        max_length = len(word)

for word in words:
    if len(word) == max_length:
        longest.append(word)

print(longest)