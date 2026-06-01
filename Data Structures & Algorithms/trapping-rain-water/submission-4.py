class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height)-1
        maxarea = 0
        leftmax,rightmax = height[l],height[r]
        while l<r:
            if height[l]<height[r]:
                l+=1
                leftmax = max(leftmax,height[l])
                maxarea += leftmax - height[l]
            else:
                r-=1
                rightmax = max(rightmax,height[r])
                maxarea += rightmax-height[r]
        return maxarea