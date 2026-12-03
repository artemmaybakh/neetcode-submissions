class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
       
    
        start_s = 0
        end_s = len(matrix) - 1

        while start_s <= end_s:
            mid_s = (end_s + start_s) // 2
            if matrix[mid_s][0] > target:
                end_s = mid_s - 1
            elif matrix[mid_s][-1] < target:
                start_s = mid_s + 1
            else: 
                break

        start_c = 0
        end_c = len(matrix[mid_s]) - 1
        
        while start_c <= end_c:
            mid_c = (end_c + start_c) // 2
            if matrix[mid_s][mid_c] > target:
                end_c = mid_c - 1
            elif matrix[mid_s][mid_c] < target:
                start_c = mid_c + 1
            else:
                return True
        
        return False
