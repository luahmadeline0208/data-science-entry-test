def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    return

==================
Answer for Task 1:
==================

def update_dictionary(dct, key, value):

    if key in dct:
        # print original value
        print(dct[key])  
    # update or add key-value pair
    dct[key] = value  
    return dct


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

==================
Answer for Task 2:
==================

my_dict = {}

update_dictionary(my_dict, "name", "Alice")

print(my_dict)

my_dict = {"age": 25}

update_dictionary(my_dict, "age", "26")

print(my_dict)