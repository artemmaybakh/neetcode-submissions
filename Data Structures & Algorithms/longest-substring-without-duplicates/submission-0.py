class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        
        max_leght = 0
        left = 0
        right = 1
        sub = s[left:right]
        
        for i in range(1, len(s)):
            while s[i] in sub:
                left += 1
                sub = s[left:right]
            
            
            right = i + 1
            sub = s[left:right]
            # print(sub) 
            if len(sub) > max_leght:
                max_leght = len(sub)
            
        return max_leght