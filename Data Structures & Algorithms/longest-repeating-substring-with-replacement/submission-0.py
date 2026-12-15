class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count_dict = {}
        left = 0
        max_window_lenght = 0
        for right in range(len(s)):
            count_dict[s[right]] = count_dict.get(s[right], 0) + 1
            max_f = max(count_dict.values())
            window_lenght = right - left + 1
           
            while window_lenght - max_f > k:
                count_dict[s[left]] -= 1
                left += 1
                window_lenght = right - left + 1
                max_f = max(count_dict.values())
            
            max_window_lenght = max(max_window_lenght, window_lenght)    
        return max_window_lenght