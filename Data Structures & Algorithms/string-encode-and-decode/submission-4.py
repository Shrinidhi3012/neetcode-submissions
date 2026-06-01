"""
1) Encode:we will convert list of string to 1 string 
2) we will add len(string) + # before each string that is add to 1 string
3) Decode: to decode the 1 string to list of strings:
    we will get the len of string and # then iterate through string and seperate them
"""

class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += str(len(s)) + '#' + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i  = 0
        while i < len(s):
            j = i
            while s[j]!='#':
                j +=1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        return res

