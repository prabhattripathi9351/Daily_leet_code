class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        prev = [-1] * 26
        ans = 0
        for i, ch in enumerate(s):
            c = ord(ch) - 97
            ans += (i - prev[c]) * (n - i)
            prev[c] = i
        return ans