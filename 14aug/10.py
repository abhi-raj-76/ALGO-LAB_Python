#a. multiply all the values in a dictionary
def multiply_dict_values(input_dict):
    result = 1
    for value in input_dict.values():
        result *= value
    return result

#b. add all the values in a dictionary
def add_dict_values(input_dict):
    return sum(input_dict.values())

#c. concatenate two dictionaries into one
def concatenate_dicts(dict1, dict2):
    return {**dict1, **dict2}       


        