
from collections import Counter

def min_window(s, t):
    if not s or not t:
        return ""

    target = Counter(t)
    window = {}

    have = 0
    need = len(target)

    left = 0
    result = ""
    min_length = float("inf")

    for right, char in enumerate(s):
        window[char] = window.get(char, 0) + 1

        if char in target and window[char] == target[char]:
            have += 1

        while have == need:
            current_length = right - left + 1

            if current_length < min_length:
                min_length = current_length
                result = s[left:right + 1]

            left_char = s[left]
            window[left_char] -= 1

            if left_char in target and window[left_char] < target[left_char]:
                have -= 1

            left += 1

    return result


# Test cases
print(min_window("ADOBECODEBANC", "ABC"))
print(min_window("a", "a"))
print(min_window("a", "aa"))
print(min_window("ab", "b"))
print(min_window("aa", "aa"))
