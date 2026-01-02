def evaluate_rpn():
    stack = []

    print("Enter tokens one by one (number / operator / = to finish):")
    while True:
        token = input().strip()

        # Stop on "=" and show result
        if token == "=":
            if len(stack) == 1:
                result = stack.pop()
                print("Result =", result)
            else:
                print("Error: invalid expression!")
            break

        # If token is an operator
        elif token in {"+", "-", "*", "/"}:
            if len(stack) < 2:
                print("Error: not enough operands!")
                break
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(a / b)  # or int(a/b) if integer division desired

        # Otherwise, try to parse as a number and push to stack
        else:
            try:
                number = float(token)
                stack.append(number)
            except ValueError:
                print(f"Invalid input: {token}")
                break

# Run the RPN evaluator
evaluate_rpn()
