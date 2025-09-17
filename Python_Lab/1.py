line = input("Enter a line of text: ")
words = line.lower().split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("\nWord Occurrences:")
print(word_count)
