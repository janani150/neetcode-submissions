class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row=len(matrix)
        col=len(matrix[0])
        left=0
        right=(row*col)-1

        while left<=right:
            mid=(left+right)//2
            m=mid//col
            n=mid%col
            if matrix[m][n]==target:
                return True
            elif matrix[m][n]>target:
                right=mid-1
            elif matrix[m][n]<target:
                left=mid+1
        return False

        

        