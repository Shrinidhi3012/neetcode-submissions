"""
1) here we will create a set of the nums
2) then check if there is a num-1 present:
    if yes then move on or start the sequence
3) check if num + 1 are present if yes add to sequence or end sequence
4) return highest sequence
"""
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest = 0
        for i in numset:
            if i - 1 not in numset:
                length = 1
                while (i + length) in numset:
                    length +=1
                longest = max(length,longest)
        return longest