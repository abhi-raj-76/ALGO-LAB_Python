def find_longest_word(words):
    if not words:
        return 0
    longest_word = max(words, key=len)
    return len(longest_word)

user_input = input("Enter a list of words separated by spaces: ")
word_list = user_input.split()
longest_length = find_longest_word(word_list)
print("Length of the longest word:", longest_length)
