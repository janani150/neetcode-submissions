class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k=len(s1)
        s1_counter=Counter(s1)
        s2_counter=Counter(s2[:k])

        if s1_counter==s2_counter:
            return True
        
        for i in range(k,len(s2)):
            left=s2[i-k]

            s2_counter[s2[i]]+=1

            s2_counter[left]-=1

            if s2_counter[left]==0:
                del s2_counter[left]
            if s1_counter==s2_counter:
                return True
        return False
