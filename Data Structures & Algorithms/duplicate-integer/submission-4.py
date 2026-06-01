"""
1. since we are dealing with duplicate nums we can create an empty set
2. then compare the original with the set for duplicates
3. if not present then we add the number in the set
"""
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checkset = set()
        for i in nums:
            if i in checkset:
                return True
            checkset.add(i)
        return False