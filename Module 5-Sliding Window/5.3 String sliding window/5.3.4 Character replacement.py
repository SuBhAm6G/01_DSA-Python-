"""
Problem: Longest Uniform Sensor Streak (With K Overrides)
You are given a list of integer sensor status codes `codes` (e.g., [1, 2, 1, 1, 3, 1])
and an integer `k` representing the maximum number of readings you can override
to any status code.
Return the length of the LONGEST contiguous subarray where all status codes
become identical after at most `k` overrides.

Constraints:
- Solve in strictly O(N) time (do NOT call max(freq.values()) inside the loop).
- `codes` can contain arbitrary integers.

Example:
Input: codes = [1, 2, 1, 1, 3, 1], k = 1
Output: 4
Explanation: Override 2 -> 1 in [1, 2, 1, 1] or 3 -> 1 in [1, 1, 3, 1] to get length 4.
"""

def longest_uniform_streak(codes: list[int], k: int) -> int:
    # Build your O(N) character/value replacement sliding window logic here
    freq = {}
    left = 0
    max_freq = 0
    max_len = 0
    for right,ch in enumerate(codes):
        freq[ch]=freq.get(ch, 0)+1
        max_freq = max(max_freq,freq[ch])
        while (right-left+1)-max_freq>k:
            freq[codes[left]]-=1
            left+=1
        window_len = right-left+1
        max_len=max(max_len,window_len)
    return max_len

if __name__ == "__main__":
    print(longest_uniform_streak([1, 2, 1, 1, 3, 1], 1))  # Expected: 4
    print(longest_uniform_streak([4, 4, 4, 4], 0))        # Expected: 4
    print(longest_uniform_streak([1, 2, 3, 4], 2))        # Expected: 3
    print(longest_uniform_streak([], 2))                  # Expected: 0