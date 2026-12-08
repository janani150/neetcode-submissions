class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left=0
        right=0
        count=0
        hash_map={}
        m=len(t)
        n=len(s)
        start_indice=-1
        min_len=float('inf')
        if n<m:
            return ""
        for j in range(m):
            if t[j] not in hash_map:
                hash_map[t[j]]=1
            else:
                hash_map[t[j]]+=1

        
        while right<n:
            if s[right] in hash_map:
                if hash_map[s[right]]>0:
                    count=count+1
                hash_map[s[right]]-=1
            right=right+1
            while count==m:
                if right-left < min_len:
                    min_len = right-left
                    start_indice = left
                if s[left] in hash_map:
                    hash_map[s[left]]+=1
                    if hash_map[s[left]]>0:
                        count=count-1
                
                
                left=left+1

        if start_indice == -1:
            return ""
        
        return s[start_indice:start_indice + min_len]
            

        