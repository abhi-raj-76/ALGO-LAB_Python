def count_characters_frequency(input_string):
    frequency = {}
    for char in input_string:
        frequency[char] = frequency.get(char, 0) + 1
    return frequency

user_input = input("Enter a string: ")
char_frequency = count_characters_frequency(user_input)
print("Character frequency:", char_frequency)   

