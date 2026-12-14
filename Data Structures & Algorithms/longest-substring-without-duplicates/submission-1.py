class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        
        max_leght = 0
        left = 0
        right = 1
        sub = set()
        sub.add(s[left])
        
        for i in range(1, len(s)):
            while s[i] in sub:
                sub.discard(s[left])
                left += 1
                
            
            
            right = i 
            sub.add(s[right])
            if len(sub) > max_leght:
                max_leght = len(sub)
            
        return max_leght
        