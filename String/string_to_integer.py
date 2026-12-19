
def my_atoi(s):
    i = 0
    n = len(s)

    INT_MIN = -(2 ** 31)
    INT_MAX = (2 ** 31) - 1

    # Skip leading spaces
    while i < n and s[i] == " ":
        i += 1

    # Check sign
    sign = 1

    if i < n and s[i] in "+-":
        if s[i] == "-":
            sign = -1
        i += 1

    # Convert digits
    result = 0

    while i < n and s[i].isdigit():
        digit = int(s[i])
        result = result * 10 + digit
        i += 1

    result *= sign

    # Clamp to 32-bit integer range
    result = max(INT_MIN, min(result, INT_MAX))

    return result


# Test cases
print(my_atoi("42"))
print(my_atoi("   -42"))
print(my_atoi("4193 with words"))
print(my_atoi("words and 987"))
print(my_atoi("-91283472332"))
print(my_atoi("+123"))
