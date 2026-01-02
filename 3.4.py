def decimal_to_binary(n):
    stack = []
    number = n

    while number > 0:
        remainder = number % 2
        stack.append(remainder)
        number //= 2

    binary_str = ''
    print("Division   Remainder")
    for r in reversed(stack):
        binary_str += str(r)
    return binary_str

num = 18
binary = decimal_to_binary(num)
print(f"Natural number: {num}")
print(f"Binary number: {binary}")
