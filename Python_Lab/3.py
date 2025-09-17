text = input("Enter a string: ")
char_to_find = input("Enter a character to find: ")
index = -1                      
for i in range(len(text)):
    if text[i] == char_to_find:
        index = i
        break
if index != -1:
    print(f"Character '{char_to_find}' found at index: {index}")
else:
    print(f"Character '{char_to_find}' not found in the string.")