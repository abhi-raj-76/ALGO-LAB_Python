def sort_dict_by_values(input_dict):
    return dict(sorted(input_dict.items(), key=lambda item: item[1]))

user_input = input("Enter a dictionary (key:value pairs separated by commas): ")
input_dict = dict(item.split(":") for item in user_input.split(","))
sorted_dict = sort_dict_by_values(input_dict)
print("Sorted dictionary:", sorted_dict)
