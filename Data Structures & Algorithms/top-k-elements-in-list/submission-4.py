"""
1) here we will have 1 count dict and 1 freq array
2) freq array will contain lists of number occouring in that freq index
3) we will count the occourance and then add then to their respective frequency
4) once we have the frequency we will add them to result array till k most is reached
"""

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]
        for i in nums:
            count[i] = 1 + count.get(i,0)
        for i,n in count.items():
            freq[n].append(i)
        res = []
        for i in range(len(freq)-1,0,-1):
            for n in freq[i]:
                res.append(n)
            if len(res)==k:
                return res
        
        