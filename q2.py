def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    return


====================
Answer for Task 1:
====================


def replace_all(lst, find_val, replace_val):
    #Check if lst is a list
    if not isinstance(lst, list):
        #return error if it is not a list
        raise TypeError("lst must be a list")
    #return the modified list
    return [replace_val if item == find_val else item for item in lst]
        

======================================

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"


====================
Answer for Task 2:
====================

my_list = [1, 2, 3, 4, 2, 2]
result = replace_all(my_list, 2, 5)
print(result)

my_list = ["apple", "banana", "apple"]
result = replace_all(my_list, "apple", "orange")
print(result)


