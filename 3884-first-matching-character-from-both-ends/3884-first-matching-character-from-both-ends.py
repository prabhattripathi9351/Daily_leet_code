class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        l = len(s)
        if l % 2 == 1:
            scan_length = len(s) // 2
        else:
            scan_length = len(s) // 2 - 1
        for i in range(0, scan_length + 1):
            other_i = l - 1 - i
            if s[i] == s[other_i]:
                return i
        return -1


        