class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zero_columns = set()
        zero_rows = set()

        # Find all zeros
        for row_idx, row in enumerate(matrix):
            for col_idx, val in enumerate(row):
                if val == 0:
                    zero_columns.add(col_idx)
                    zero_rows.add(row_idx)
        

        # Replace rows and columns
        for row_idx, row in enumerate(matrix):
            if row_idx in zero_rows: # If we can handle this row as a group, do it.
                matrix[row_idx] = [0] * len(row)
            else: # Otherwise, handle column at an element level
                for col_idx, val in enumerate(row):
                    if col_idx in zero_columns:
                        matrix[row_idx][col_idx] = 0