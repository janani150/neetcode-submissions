class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
       

        stack = []
        result = []

        for i in range(len(nums)):

        # Remove indices outside the window
            while stack and stack[0] <= i-k:
                stack.pop(0)

        # Maintain decreasing order
            while stack and nums[stack[-1]] <= nums[i]:
                stack.pop()

            stack.append(i)

        # Store maximum after first window
            if i >= k-1:
                result.append(nums[stack[0]])

        return result
        