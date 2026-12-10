"""
Problem: Permutation in Log Stream
Given two lowercase strings `pattern` and `text`, return True if ANY permutation
(anagram) of `pattern` appears as a contiguous substring inside `text`.
Otherwise, return False.

Constraints:
- Solve in O(N) time using a fixed-size character-frequency sliding window.
- Exit early (return True immediately) as soon as a match is found.

Example:
Input: pattern = "ab", text = "eidbaooo"
Output: True (Because "ba" is a permutation of "ab")

Input: pattern = "ab", text = "eidboaoo"
Output: False
"""
from collections import Counter 
def contains_permutation(pattern: str, text: str) -> bool:
    # Build your O(N) character-frequency sliding window logic here
    if len(text)<len(pattern):
        return False
    k = len(pattern)
    pattern_counter = Counter(pattern)
    window_counter = Counter(text[:k])
    if pattern_counter == window_counter:
        return True
    for i in range(k, len(text)):
        window_counter[text[i]]+=1
        window_counter[text[i-k]]-=1
        if window_counter[text[i-k]]==0: del window_counter[text[i-k]]
        if window_counter == pattern_counter:
            return True
    return False

if __name__ == "__main__":
    print(contains_permutation("ab", "eidbaooo"))   # Expected: True
    print(contains_permutation("ab", "eidboaoo"))   # Expected: False
    print(contains_permutation("adc", "dcda"))      # Expected: True
    print(contains_permutation("hello", "hi"))      # Expected: False