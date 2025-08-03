import heapq

class Solution:
    def minimumTime(self, grid: list[list[int]]) -> int:
        if grid[0][1] > 1 and grid[1][0] > 1:
            return -1
        n, m = len(grid), len(grid[0])
        direction = [(0, -1),(0, 1),(1, 0), (-1, 0)]
        visited = set()
        queue = [(grid[0][0], 0, 0)]

        while queue:
            time, x, y = heapq.heappop(queue)

            if (x, y) == (n-1, m-1):
                return time
            
            if (x, y) in visited:
                continue
            
            visited.add((x, y))

            for dx, dy in direction:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < n and 0 <= ny < m and (x, y) in visited):
                    continue
                
                wait_time = (1 if (grid[nx][ny] - time) % 2 == 0 else 0)
                next_time = max(grid[nx][ny] + wait_time, time + 1)
                heapq.heappush(queue, (next_time, nx, ny))
                
        return -1
                
grid = [[0,1,3,2],
        [5,1,2,5],
        [4,3,8,6]]
s = Solution()
print(s.minimumTime(grid))