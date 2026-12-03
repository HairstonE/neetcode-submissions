class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def bfs(r, c):
            q = deque([(r, c)])

            while q:
                row, col = q.popleft()

                dirs = [(row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)]

                for dr, dc in dirs:
                    if 0 <= dr < len(grid) and 0 <= dc < len(grid[0]) and grid[dr][dc] == "1":
                        grid[dr][dc] = "0"
                        q.append((dr, dc))

        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1":
                    count += 1
                    grid[i][j] = "0"
                    bfs(i, j)

        return count
