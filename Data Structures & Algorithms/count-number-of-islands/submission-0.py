class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        for row_idx in range(len(grid)):
            for col_idx in range(len(grid[row_idx])):
                if grid[row_idx][col_idx] == '1':
                    num_islands += 1
                    self.clear_island(grid, row_idx, col_idx)
        return num_islands

    def clear_island(self, grid, row_idx, col_idx):
        if row_idx < 0 or row_idx >= len(grid):
            return
        if col_idx < 0 or col_idx >= len(grid[0]):
            return
        if grid[row_idx][col_idx] == '0':
            return
        grid[row_idx][col_idx] = '0'
        self.clear_island(grid, row_idx - 1, col_idx)
        self.clear_island(grid, row_idx + 1, col_idx)
        self.clear_island(grid, row_idx, col_idx - 1)
        self.clear_island(grid, row_idx, col_idx + 1)