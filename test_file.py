# This is a single line comment that should be removed
import os  # This inline comment should be removed
import sys

# This function does something important
def example_function(param1, param2):  # This trailing comment should be removed
    # This is a comment inside a function
    # Another comment before code
    result = param1 + param2  # Inline comment that should be removed
    
    # Comment before return
    return result  # Trailing comment on return statement

# Class definition comment
class ExampleClass:  # Trailing comment on class
    # Comment in class
    def __init__(self, value):  # Constructor comment
        # Comment in constructor
        self.value = value  # Field assignment comment
        
    # Method comment
    def get_value(self):  # Trailing comment on method
        # Comment in method
        return self.value  # Return comment

# Variable assignment with comment
x = 10  # This is a variable comment
y = 20  # Another variable comment

# Loop comment
for i in range(5):  # Loop explanation
    # Inside loop comment
    print(f"Number: {i}")  # Print statement comment

# Conditional comment
if x > 5:  # Condition explanation
    # Inside if block
    print("x is greater than 5")  # Print comment
else:  # Else comment
    # Inside else block
    print("x is not greater than 5")  # Else print comment

# String with # character that should NOT be removed
test_string = "This is a string with # character"  # Only this comment should be removed

# String with # character in multiline string that should NOT be removed
multiline_string = """
This is a multiline string.
It contains # character that should remain.
Because it's inside a string.
"""

# Final comment at the end of file
print("Script completed")  # Final print comment