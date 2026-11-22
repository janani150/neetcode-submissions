class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=set()
        left=0
        res=0

        for r in range(len(s)):
            while s[r] in l:
                l.remove(s[left])
                left+=1
            l.add(s[r])
            res=max(res,r-left+1)
        return res