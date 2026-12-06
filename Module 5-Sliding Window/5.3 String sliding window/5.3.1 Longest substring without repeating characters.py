"""
Problem: Longest Unique Token Substring
Given a string `s`, return the ACTUAL longest contiguous substring that contains
no repeating characters. If there is a tie in length, return the FIRST one that appears.
If `s` is empty, return "".

Constraints:
- Solve in strictly O(N) time using the `last_seen` index-jump optimization.
- Do NOT slice `s` inside the loop (slice only once at the return statement).

Example:
Input: s = "abcaefg"
Output: "bcaefg"

Input: s = "abba"
Output: "ab" (Both "ab" and "ba" have length 2; return the first one)
"""

def longest_unique_substring(s: str) -> str:
    # Build your O(N) last_seen index-jump logic here
    last_seen={}
    max_len=0
    l=0
    r=0
    best_l=0
    for r,ch in enumerate(s):
        if ch in last_seen and last_seen[ch]>=l:
            l=last_seen[ch]+1
        last_seen[ch]=r
        if (r-l+1)>max_len:
            max_len=r-l+1
            best_l=l
            
    return s[best_l:best_l+max_len]

if __name__ == "__main__":
    print(longest_unique_substring("abcaefg"))  # Expected: "bcaefg"
    print(longest_unique_substring("abba"))     # Expected: "ab"
    print(longest_unique_substring("bbbbb"))    # Expected: "b"
    print(longest_unique_substring(""))         # Expected: ""