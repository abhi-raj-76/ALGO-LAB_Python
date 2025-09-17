
def ordinal_values(word):
    return [ord(char) for char in word]
word = input("Enter a word: ")
ord_values = ordinal_values(word)
print("Ordinal values of each character:", ord_values)
