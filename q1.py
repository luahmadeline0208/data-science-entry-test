def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    return

===================
Answer for Task 1:
===================


def swap(x, y):
    # Check if both are numeric
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Swap values
    x, y = y, x

    # Print swapped values
    print("x =", x)
    print("y =", y)


============================
# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17


===================
Answer for Task 2:
===================

def swap(x, y):
    # Check if both are numeric
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Swap values
    x, y = y, x

    # Print swapped values
    print("x =", x)
    print("y =", y)

# Call the function

swap("apples", 10)
Swap(9,17)
