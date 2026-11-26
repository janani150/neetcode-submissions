class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def total_hour(piles,mid):
            th=0
            for i in range(len(piles)):
                total=(piles[i]+mid-1)//mid
                th+=total
            return th

        left=1
        right=max(piles)
        ans=right
        
        while left<=right:
            mid=(left+right)//2
            th=total_hour(piles,mid)
            if th<=h:
                ans=mid
                right=mid-1
            elif th>h:
                left=mid+1
        return ans
    
        
        
        