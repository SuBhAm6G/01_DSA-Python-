"""
Problem: Longest Reliable Log Streak
You are given a string `logs` consisting only of 'S' (Success) and 'E' (Error),
and a non-negative integer `max_errors`.
Return the length of the LONGEST contiguous substring that contains
AT MOST `max_errors` occurrences of 'E'.

Constraint: Solve in O(N) time and O(1) space.

Example:
Input: logs = "SSESEEES", max_errors = 2
Output: 5
Explanation: The substring "SSESE" (indices 0 to 4) has 2 errors and length 5.
"""

def longest_reliable_streak(logs: str, max_errors: int) -> int:
    # Build your O(N) variable-size sliding window logic here
    l = 0
    r = 0
    e_count = 0
    best_len = 0
    for r in range(len(logs)):
        if logs[r]=='E':
            e_count+=1
        while e_count>max_errors:
            e_count-= 1 if logs[l]=='E' else 0
            l+=1

        window_len=r-l+1
        best_len=max(best_len, window_len)
    return best_len

if __name__ == "__main__":
    print(longest_reliable_streak("SSESEEES", 2))  # Expected: 5
    print(longest_reliable_streak("EESSSES", 1))   # Expected: 5
    print(longest_reliable_streak("EEE", 0))       # Expected: 0
    print(longest_reliable_streak("SSS", 0))       # Expected: 3