"""
Problem: Longest Subarray with Bounded Frequency
You are given a list of integers `nums` and a positive integer `max_freq`.
Return the length of the LONGEST contiguous subarray in which EVERY element
appears AT MOST `max_freq` times.

Constraint: Solve in O(N) time (do NOT call max(freq.values()) in the loop).

Example:
Input: nums = [1, 2, 3, 1, 2, 3, 1, 2], max_freq = 2
Output: 6
Explanation: [1, 2, 3, 1, 2, 3] has each element appearing at most 2 times (length 6).
"""

def longest_bounded_freq_subarray(nums: list[int], max_freq: int) -> int:
    # Build your O(N) variable-size window + frequency map logic here
    l = 0
    freq={}
    max_len=0
    current_len=0
    for right in range(len(nums)):
        freq[nums[right]]=freq.get(nums[right],0)+1
        while freq[nums[right]]>max_freq:
            freq[nums[l]]-=1
            if freq[nums[l]]==0:
                del freq[nums[l]]
            l+=1
        current_len=right-l+1
        max_len=max(max_len,current_len)
    return max_len

if __name__ == "__main__":
    print(longest_bounded_freq_subarray([1, 2, 3, 1, 2, 3, 1, 2], 2))  # Expected: 6
    print(longest_bounded_freq_subarray([1, 2, 1, 2, 1, 2], 1))        # Expected: 2
    print(longest_bounded_freq_subarray([5, 5, 5, 5], 2))              # Expected: 2
    print(longest_bounded_freq_subarray([1, 2, 3], 1))                 # Expected: 3