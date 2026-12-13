class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        raw = s.encode("ascii")
        acc = 0
        i = 0
        while i + 1 < n:
            acc = (acc << 16) + 257 * raw[i] + raw[i + 1] - 48
            i += 2
        if i < n:
            acc = (acc << 8) + raw[i]
        return acc.to_bytes(n, "big").decode("ascii")