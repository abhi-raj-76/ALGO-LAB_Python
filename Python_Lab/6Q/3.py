
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    no_vowels = ""
    for char in text:
        if char not in vowels:
            no_vowels += char
    return no_vowels        
text = input("Enter a string: ")
no_vowels = remove_vowels(text)
print("String after removing vowels:", no_vowels)