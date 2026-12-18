class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        left = 0
        right = k
        q = deque()
        res = []
        for i in range(left, right):
            
            while q and nums[i] > q[-1]:
                q.pop()
                
            q.append(nums[i])
            
        # print(q)   
        res.append(q[0])    
        
        for right in range(k, len(nums)):

            if q[0] == nums[left]:
                q.popleft()
                
            while q and nums[right] > q[-1]:
                q.pop()
            q.append(nums[right])
                
            left += 1
            res.append(q[0])
                        
        return res 