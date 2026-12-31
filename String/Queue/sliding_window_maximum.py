
from collections import deque

def max_sliding_window(nums, k):
    dq = deque()
    result = []

    for i in range(len(nums)):

        # Remove indices outside the current window
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Remove smaller elements from the back
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # Add maximum when the first window is complete
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# Test cases
print(max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3))
print(max_sliding_window([1], 1))
print(max_sliding_window([1, -1], 1))
print(max_sliding_window([9, 11], 2))
print(max_sliding_window([4, 3, 2, 1], 2))
