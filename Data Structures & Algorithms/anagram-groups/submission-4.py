"""
1) we will create a defaultdict of list
2) we will also create count array with char count in each string
   for count we are using ascii values
3) Dict will contain key:value count:list same strings
4) Loop through each string and and return the values of each key
"""
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] +=1
            res[tuple(count)].append(s)
        return list(res.values())