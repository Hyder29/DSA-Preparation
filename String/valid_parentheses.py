
def is_valid(s):
    stack = []

    brackets = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:
        if char in brackets.values():
            stack.append(char)

        else:
            if not stack or stack[-1] != brackets[char]:
                return False

            stack.pop()

    return len(stack) == 0


# Test cases
print(is_valid("()"))
print(is_valid("()[]{}"))
print(is_valid("(]"))
print(is_valid("([)]"))
print(is_valid("{[]}"))
print(is_valid("((("))
