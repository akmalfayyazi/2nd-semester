from collections import deque
import sys
input = sys.stdin.readline

def bfs(x, y, labirin, visited, direction):
    queue = deque([(x, y)])
    visited[x][y] = True

    while queue:
        x, y = queue.popleft()

        if labirin[x][y] == 'B':
            return x, y
        
        for dir, dx, dy in direction:
            nx, ny = x+dx, y+dy

            if 0 <= nx < len(labirin) and 0 <= ny < len(labirin[0]) and not visited[nx][ny] and labirin[nx][ny] != '#':
                visited[nx][ny] = True
                parent[nx][ny] = (x, y, dir)
                queue.append((nx, ny))
    return None
    
def build_path(end_x, end_y):
    path = []
    while parent[end_x][end_y]:
        dx, dy, dir = parent[end_x][end_y]
        path.append(dir)
        end_x, end_y = dx, dy
    return path[::-1]

n, m = map(int, input().split())
labirin = [list(input().strip()) for _ in range(n)]
direction = [('L', 0, -1), ('R', 0, 1), ('D', 1, 0), ('U', -1, 0)]
visited = [[False for _ in range(m)] for _ in range(n)]
parent = [[None]*m for _ in range(n)]

for i in range(n):
    for j in range(m):
        if labirin[i][j] == 'A':
            x_A, y_A = i, j
            found = True
            break

end = bfs(x_A, y_A, labirin, visited, direction)

if end:
    result = ''.join(build_path(*end))
    print(f'YES\n{len(result)}\n{result}')
else:
    print('NO')