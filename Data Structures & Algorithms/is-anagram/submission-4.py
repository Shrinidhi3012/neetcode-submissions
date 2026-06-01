"""
1) check the lengths first to check if same characters
2)create empty dictionaries to collect char and their counts
3) check if both the dictionaries are same
"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        cs, ct = {}, {}
        for i in range(len(s)):
            cs[s[i]] = 1 + cs.get(s[i],0)
            ct[t[i]] = 1 + ct.get(t[i],0)
        return cs == ct