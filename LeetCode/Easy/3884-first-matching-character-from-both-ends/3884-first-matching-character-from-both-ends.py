class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        m = int((n+1)/2)
        for i in range(m):
            if s[i] == s[n-i-1]:
                return i
        return -1