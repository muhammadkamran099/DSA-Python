def maxScore(cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        left_sum = 0
        right_sum = 0
        max_point = 0
        if n == k:
            return sum(cardPoints)
        for i in range(0, k):
            left_sum += cardPoints[i]
        max_point = max(max_point, left_sum)
        right_index = n - 1
        for i in range(k - 1, -1, -1):
            left_sum -= cardPoints[i]
            right_sum += cardPoints[right_index]
            max_point = max(max_point, left_sum + right_sum)
            right_index -= 1
        return max_point

cards = [1, 2, 3, 4, 5, 5, 6, 1, 2]
k = 3


print(maxScore(cards, k))