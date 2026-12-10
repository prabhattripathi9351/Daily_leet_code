class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = dict()
        for x, y in reversed(operations):
            mp[x] = mp.get(y, y)
        return [mp.get(x, x) for x in nums]