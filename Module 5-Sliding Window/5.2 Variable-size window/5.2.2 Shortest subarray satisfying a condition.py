"""
Problem: Fastest Quota Achievement
You are given a list of non-negative integers `daily_sales` representing revenue
earned each day, and a positive integer `quota`.
Return the MINIMUM number of consecutive days required to achieve a total revenue
of AT LEAST `quota`. If it is impossible to reach the quota even across all days,
return 0.

Constraint: Solve in O(N) time and O(1) space.

Example:
Input: daily_sales = [10, 5, 2, 6, 15, 4], quota = 19
Output: 2
Explanation: [6, 15] sums to 21 (>= 19) and [15, 4] sums to 19 (>= 19), both length 2.
"""

def min_days_to_quota(daily_sales: list[int], quota: int) -> int:
    # Build your O(N) shortest-window sliding window logic here
    left = 0
    min_len = float('inf')
    current_sum=0
    for right in range(len(daily_sales)):
        current_sum+=daily_sales[right]
        days_len= right-left+1
        while current_sum>=quota:
            min_len=min(days_len,min_len)
            current_sum-=daily_sales[left] 
            left+=1
            days_len-=1
    return 0 if min_len==float('inf') else min_len
        

if __name__ == "__main__":
    print(min_days_to_quota([10, 5, 2, 6, 15, 4], 19))  # Expected: 2
    print(min_days_to_quota([2, 3, 1, 2, 4, 3], 7))     # Expected: 2
    print(min_days_to_quota([1, 1, 1, 1], 10))          # Expected: 0
    print(min_days_to_quota([5, 1, 3, 20], 15))         # Expected: 1