
text = input("Enter a string: ")
if len(text) > 1:
    exchanged_text = text[-1] + text[1:-1] + text[0]            
else:
    exchanged_text = text
print("String after exchanging first and last characters:", exchanged_text)     