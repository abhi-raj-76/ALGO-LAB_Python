#write a program by taking input form the user and perform merge of two tuple and remove duplicates
def merge_tuples(tuple1, tuple2):
    merged = tuple1 + tuple2
    return tuple(set(merged))

user_input1 = input("Enter the first tuple (comma-separated): ")
input_tuple1 = tuple(int(x.strip()) for x in user_input1.split(","))
user_input2 = input("Enter the second tuple (comma-separated): ")
input_tuple2 = tuple(int(x.strip()) for x in user_input2.split(","))

result = merge_tuples(input_tuple1, input_tuple2)
print("Merged tuple without duplicates:", result)