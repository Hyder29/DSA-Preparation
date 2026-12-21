
from collections import Counter

def find_anagrams(s, p):
    result = []

    if len(p) > len(s):
        return result

    p_count = Counter(p)
    window = Counter(s[:len(p)])

    if window == p_count:
        result.append(0)

    for right in range(len(p), len(s)):
        new_char = s[right]
        old_char = s[right - len(p)]

        window[new_char] += 1
        window[old_char] -= 1

        if window[old_char] == 0:
            del window[old_char]

        if window == p_count:
            result.append(right - len(p) + 1)

    return result


# Test cases
print(find_anagrams("cbaebabacd", "abc"))
print(find_anagrams("abab", "ab"))
print(find_anagrams("aaaa", "aa"))
print(find_anagrams("hello", "xyz"))
