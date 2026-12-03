from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        i = 0
        n = len(nums)
        maxList = []
        for j in range(1,n+1):
            self.addIncoming(q, nums, j-1)
            if j - i == k:
                maxList.append(nums[q[0]])
                if i == q[0]:
                    q.popleft()
                i += 1
        return maxList


    def addIncoming(self, q, nums, k):
        while len(q) != 0 and nums[q[-1]] < nums[k]:
            q.pop()
        q.append(k)
        