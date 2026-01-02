def reverse_string_with_stack(text):
    """Reverses a string using a stack."""
    stack = []  # Initialize an empty stack

    # Push each character onto the stack
    for char in text:
        stack.append(char)

    # Pop characters from the stack to form the reversed string
    reversed_text = ''
    while stack:
        reversed_text += stack.pop()

    return reversed_text


# Main program: get input from the user and reverse it
input_text = input("Enter text to reverse: ")
reversed_text = reverse_string_with_stack(input_text)
print("Reversed text:", reversed_text)
