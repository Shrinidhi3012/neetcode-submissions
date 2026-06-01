"""
1) lets create a dictionary where key:value is num:index
2) we will check the if the diff of the num and target exist in array
3) if yes we return diff index and num index
4) if no then add num and its index as key:value
"""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = {}
        for i,n in enumerate(nums):
            diff = target - n
            if diff in res:
                return [res[diff],i]
            res[n] = i


        