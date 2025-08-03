class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        n = len(hours)
        prefix_sum = [0] * (n + 1)
        for i in range(n):
            prefix_sum[i + 1] = prefix_sum[i] + (1 if hours[i] > 8 else -1)

        max_length = 0
        stack = []
        for i in range(n + 1):
            if not stack or prefix_sum[stack[-1]] > prefix_sum[i]:
                stack.append(i)

        for j in range(n, -1, -1):
            while stack and prefix_sum[stack[-1]] < prefix_sum[j]:
                max_length = max(max_length, j - stack.pop())

        return max_length

s = Solution()
hours = [9, 9, 6, 0, 6, 9]
result = s.longestWPI(hours)
print(result)