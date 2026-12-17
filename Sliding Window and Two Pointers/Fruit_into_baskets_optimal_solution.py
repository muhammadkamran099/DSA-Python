nums = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4, 5]
def fruitIntoBaskets(nums):
    n = len(nums)
    my_dict = {}
    left = 0
    right = 0
    max_length = 0
    while right < n:
        my_dict[nums[right]] = my_dict.get(nums[right], 0) + 1
        while len(my_dict) > 2:
            my_dict[nums[left]] -= 1
            if my_dict[nums[left]] == 0:
                del my_dict[nums[left]]
            left += 1
        if len(my_dict) <= 2:
            max_length = max(max_length, right - left + 1)
        right += 1
    return max_length

print(fruitIntoBaskets(nums))