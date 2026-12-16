class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False    
        
        d1 = {chr(i): 0 for i in range(ord('a'), ord('z') + 1)}
        d2 = {chr(i): 0 for i in range(ord('a'), ord('z') + 1)}
        
        for el in s1:
            d1[el] += 1
        
        for i in range(len(s1)):
            d2[s2[i]] += 1    
    
        left = 0
        right = len(s1)
        
        while right < len(s2):
            if d1 == d2:
                return True
            
            d2[s2[left]] -= 1
            d2[s2[right]] += 1
            
            left += 1
            right += 1
            
        if d1 == d2:
                return True    
                
        return False      