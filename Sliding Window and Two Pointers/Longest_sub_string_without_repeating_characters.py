# def lengthOfLongestSubstring(s):
#     my_dict = {}
#     s = s.lower()
#     n = len(s)
#     left = 0
#     right = 0
#     maxi = 0
#     while right < n:
#         if s[right] in my_dict:
#             left = max(left, my_dict[s[right]] + 1)
#         maxi = max(maxi, right - left + 1)
#         my_dict[s[right]] = right
#         right += 1
#     return maxi








def lengthOfLongestSubstring(s):
    my_dict = {}
    right = 0
    left = 0
    maxi = 0
    n = len(s)
    while right < n:
        if s[right] in my_dict:
            left = max(left, my_dict[s[right]] + 1)
        maxi = max(maxi, right - left + 1)
        my_dict[s[right]] = right
        right += 1
    return maxi

s = "ABHFGGDEHGI"

print(lengthOfLongestSubstring(s))