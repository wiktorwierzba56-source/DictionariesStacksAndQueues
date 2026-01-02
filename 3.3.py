import queue

expression1 = "[(2+3)*4]/5-6+({7*8)+[4]}"  # brackets ok
expression2 = "[(2+3]/4)"                  # brackets not correct
expression3 = "(-2-3+4/(5/6)"             # brackets not correct

def brackets_ok(expression):
    stack = []
    matching = {')':'(', '}':'{', ']':'['}

    for char in expression:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack[-1] != matching[char]:
                return False
            stack.pop()
    return len(stack) == 0

if brackets_ok(expression1):
    print("Expression1: Brackets are correct")
else:
    print("Expression1: Brackets are NOT correct")

if brackets_ok(expression2):
    print("Expression2: Brackets are correct")
else:
    print("Expression2: Brackets are NOT correct")

if brackets_ok(expression3):
    print("Expression3: Brackets are correct")
else:
    print("Expression3: Brackets are NOT correct")
