
def next_greater_elements(nums):
    n = len(nums)
    result = [-1] * n
    stack = []

    for i in range(2 * n):
        current_index = i % n

        while stack and nums[stack[-1]] < nums[current_index]:
            index = stack.pop()
            result[index] = nums[current_index]

        if i < n:
            stack.append(current_index)

    return result


# Test cases
print(next_greater_elements([1, 2, 1]))
print(next_greater_elements([1, 2, 3, 4, 3]))
print(next_greater_elements([5, 4, 3, 2, 1]))
print(next_greater_elements([2, 2, 2]))
print(next_greater_elements([3, 8, 4, 1, 2]))
