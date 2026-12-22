class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS,COLS = len(matrix), len(matrix[0])
        left,right = 0, ROWS - 1

        while left <= right:
            mid = (left + right) // 2

            if target > matrix[mid][-1]:
                left = mid + 1

            elif target < matrix[mid][0]:
                right = mid - 1

            else:
                break

        if not (left <= right ):
            return False


        l,r = 0,COLS - 1
        mid = (left + right) // 2
        while l <= r:
            m = (l + r) // 2

            if target < matrix[mid][m]:
                r = m - 1

            elif target > matrix[mid][m]:
                l = m + 1

            else:
                return True 

        return False 
