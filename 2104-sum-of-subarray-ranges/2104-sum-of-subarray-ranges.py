class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        stack = []
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] < nums[i]):
                j = stack.pop()
                left = j - (stack[-1] if stack else -1)
                right = i - j
                ans += nums[j] * left * right
            stack.append(i)
        stack = []
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                j = stack.pop()
                left = j - (stack[-1] if stack else -1)
                right = i - j
                ans -= nums[j] * left * right
            stack.append(i)
        return ans