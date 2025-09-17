def count_character_occurrences(input_list, char_to_find):
    count = 0
    for item in input_list:
        count += item.count(char_to_find)
    return count    

input_list = input("Enter a list of strings separated by spaces: ").split()
char_to_find = input("Enter a character to find: ")
occurrences = count_character_occurrences(input_list, char_to_find)
print(f"Character '{char_to_find}' found {occurrences} times in the list.")     



