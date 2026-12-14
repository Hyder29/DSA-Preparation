
def is_anagram(s, t):
    if len(s) != len(t):
        return False

    frequency = {}

    for char in s:
        frequency[char] = frequency.get(char, 0) + 1

    for char in t:
        if char not in frequency or frequency[char] == 0:
            return False

        frequency[char] -= 1

    return True


# Test cases
print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
print(is_anagram("listen", "silent"))
print(is_anagram("hello", "bello"))
