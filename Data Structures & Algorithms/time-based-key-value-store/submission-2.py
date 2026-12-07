class TimeMap:
    def __init__(self):
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.d:
            self.d[key].append((timestamp, value))
        else:
            self.d[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        # print(self.d)
        res = None
        if key in self.d:
            ls = self.d[key]
        else: 
            return ""
        start = 0
        end = len(ls) - 1
        
        while start <= end:
            mid = (end + start) // 2
            
            if timestamp >= ls[mid][0]:
                start = mid + 1
                res = mid
            else:
                
                end = mid - 1
        
        if res is None:
            return ""
            
        return ls[res][1]
        
