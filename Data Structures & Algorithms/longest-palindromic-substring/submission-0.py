class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""

        start, max_len = 0, 0

        def expand(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - l - 1

        for i in range(len(s)):
            for l, r in ((i, i), (i, i + 1)):
                cur_start, cur_len = expand(l, r)
                if cur_len > max_len:
                    start, max_len = cur_start, cur_len

        return s[start : start + max_len]