s = "malayalam"


# Two Pointer
def if_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True


# print(if_palindrome(s))

"""
1. Valid Anagram (collections.Counter)
Two strings are anagrams if they contain the same characters with the same frequencies.
"""

from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    # print(Counter(s), Counter(t))
    return Counter(s) == Counter(t)


# Examples
print(is_anagram("listen", "silent"))  # True
print(is_anagram("rat", "car"))  # False

"""
2. Reverse Words in a Sentence Without Built-in Shortcuts (Two Pointers)
Avoids .split(), [::-1], .reverse(), and .join().
"""


def reverse_words(s: str) -> str:
    return " ".join(s.split()[::-1])


# Example
print(reverse_words("  hello   world  from python  "))
# Output: "python from world hello"

# Avoids .split(), [::-1], .reverse(), and .join().


def reverse_words(s: str) -> str:
    # 1. Extract words manually
    words = []
    word = ""
    for ch in s:
        if ch != " ":
            word += ch
        elif word:
            words.append(word)
            word = ""
    if word:
        words.append(word)

    # 2. Reverse the list of words in place using two pointers
    left, right = 0, len(words) - 1
    while left < right:
        words[left], words[right] = words[right], words[left]
        left += 1
        right -= 1

    # 3. Rebuild the sentence manually
    result = ""
    for i in range(len(words)):
        result += words[i]
        if i < len(words) - 1:
            result += " "
    return result


# Example
print(reverse_words("  hello   world  from python  "))
# Output: "python from world hello"
