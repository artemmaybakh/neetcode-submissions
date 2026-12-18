class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
            
        d_t = {}
        
        min_length = float("inf")
        left_res = 0
        right_res = 0
        
        for el in t:
            d_t.setdefault(el, 0)
            d_t[el] += 1
            
        have = 0 
        need = len(d_t)
        left = 0
        
        d_s = {}
        
        for right in range(len(s)):
            
            if s[right] in d_t:
                d_s.setdefault(s[right], 0)
                d_s[s[right]] += 1

                if d_s[s[right]] == d_t[s[right]]:
                    have += 1
            
            while have == need:
                if (right - left + 1) < min_length:
                    min_length = (right - left + 1)
                    left_res = left
                    right_res = right
                    
                if s[left] in d_s:
                    d_s[s[left]] -= 1
                    if d_s[s[left]] < d_t[s[left]]:
                        have -= 1

                left += 1
        
        if  min_length == float("inf") :  
            return ""
            
        return s[left_res : right_res + 1]