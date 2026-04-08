def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """
    return

=================
Answer to Task 1:
=================


def check_divisibility(num, divisor):
    #Check num and divisor must be an integer 
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        #return error if num and divisor is not an integer
        raise TypeError("Both num and divisor must be numeric")      
    if divisor == 0:
        #return error if divisor is zero
        raise ValueError("Divisor cannot be zero")
        #return True if num is divisible by divisor
    return num % divisor == 0
     
=================

# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
# - 7, 3

=================
Answer to Task 2:
=================

print(check_divisibility(10, 2))
print(check_divisibility(7, 3))
