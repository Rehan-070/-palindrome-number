def is_palindrome_string(num):
    # Convert the number to a string and compare with its reverse
    return str(num) == str(num)[::-1]

# Test cases
print(is_palindrome_string(121))   # Returns True
print(is_palindrome_string(-121))  # Returns False
print(is_palindrome_string(123))   # Returns False
