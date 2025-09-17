def generate_positive_list(input_list):
    positive_list = []
    for num in input_list:
        if num > 100:
            positive_list.append('over')
        else:
            positive_list.append(num)
    return positive_list        
input_list = [int(x) for x in input("Enter a list of integers separated by spaces: ").split()]
positive_list = generate_positive_list(input_list)
print("List with 'over' for values greater than 100:", positive_list)
