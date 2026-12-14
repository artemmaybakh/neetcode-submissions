class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:        
        max_leght = 0
        left = 0
        sub = set()
        
        for i in range(len(s)):
            while s[i] in sub:
                sub.discard(s[left])
                left += 1
            sub.add(s[i])
            if len(sub) > max_leght:
                max_leght = len(sub)
            
        return max_leght
        