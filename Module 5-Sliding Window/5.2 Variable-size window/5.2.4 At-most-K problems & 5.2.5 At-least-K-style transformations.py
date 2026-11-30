"""
Problem: Subarrays with Exactly K Anomalies (Odd Numbers)
You are given a list of integers `readings` and a non-negative integer `k`.
An odd number represents a sensor anomaly.
Return the TOTAL NUMBER of contiguous subarrays that contain
EXACTLY `k` odd numbers.

Constraint: Solve in O(N) time and O(1) space using the At-Most-K transformation.

Example:
Input: readings = [1, 1, 2, 1, 1], k = 3
Output: 2
Explanation: The valid subarrays are [1, 1, 2, 1] and [1, 2, 1, 1].
"""
def at_most(readings: list[int], k:int)->int:
    if k<0:
        return 0
    l=0
    odd_count=0
    count=0
    for right in range(len(readings)):
        odd_count+=1 if readings[right]%2!=0 else 0
        while odd_count>k:
            odd_count-=1 if readings[l]%2!=0 else 0
            l+=1
        count+=right-l+1
    return count

# def at_least(readings: list[int], k:int)->int:
#     total_subarrays=len(readings)*(len(readings)+1)/2
#     return total_subarrays - at_most(k)

def count_exact_k_anomalies(readings: list[int], k: int) -> int:
    # Build your O(N) helper at_most(limit) and return at_most(k) - at_most(k - 1)
    return at_most(readings, k)-at_most(readings,k-1)

if __name__ == "__main__":
    print(count_exact_k_anomalies([1, 1, 2, 1, 1], 3))             # Expected: 2
    print(count_exact_k_anomalies([2, 4, 6], 1))                   # Expected: 0
    print(count_exact_k_anomalies([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2))  # Expected: 16
    print(count_exact_k_anomalies([2, 4, 1, 6], 0))                # Expected: 4