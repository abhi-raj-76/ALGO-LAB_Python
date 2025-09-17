
def word_length_dictionary(sentence):
    words = sentence.split()
    return {word: len(word) for word in words}

user_input = input("Enter a sentence: ")
result = word_length_dictionary(user_input)
print("Word length dictionary:", result)

