class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n=len(nums)
        left=0
        right=n-1

        if n==1:
            if target==nums[0]:
                return 0
            

        while left<=right:
            mid=(left+right)//2
            if nums[mid]>target:
                right=right-1
            elif nums[mid]<target:
                left=left+1
            elif nums[mid]==target:
                return mid
        return -1
        
        