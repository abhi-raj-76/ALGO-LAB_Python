text = input("Enter a string: ")
vowels = "aeiouAEIOU"
no_vowels = ""
for char in text:
    if char not in vowels:
        no_vowels += char
print("String after removing vowels:", no_vowels)
