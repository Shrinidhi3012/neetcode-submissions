class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cset = set()
        l = 0
        res = 0
        for r in range(len(s)):
            while s[r] in cset:
                cset.remove(s[l])
                l +=1
            res = max(res,r-l+1)
            cset.add(s[r])
        return res