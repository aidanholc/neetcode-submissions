class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        rows = len(word1) + 1
        cols = len(word2) + 1

        # Set up start of dp matrix 
        matrix = [[0 for _ in range(cols)] for _ in range(rows)]
        matrix[0] = list(range(cols))
        for i in range(rows):
            matrix[i][0] = i

        for y in range(1, rows):
            for x in range(1, cols):
                if word1[y - 1] == word2[x - 1]:
                    matrix[y][x] = matrix[y-1][x-1]
                else:
                    cost = 1                    
                    matrix[y][x] = min(
                        [
                            matrix[y-1][x],
                            matrix[y][x-1],
                            matrix[y-1][x-1]
                        ]) + cost
        return matrix[rows - 1][cols - 1]