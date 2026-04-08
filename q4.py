def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    return


===================
Answer to task 1:
===================

def string_reverse(s):
   
    #Check s is a string
    if not isinstance(s, str):
        #return error if s is not a string
        raise TypeError("Input must be a string")
    #return the revised string
    return s[::-1]
   

=========================

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

===================
Answer to task 2:
===================

string_reverse("Hello World")
string_reverse("Python")
