from collections import deque

n, m = map(int, input().split())
ar = [input().strip() for _ in range(n)]
visited = [[False]*m for _ in range(n)]
br = [['']*m for _ in range(n)]
path = []

reverse = {'L': (0, 1), 'R': (0, -1), 'U': (1, 0), 'D': (-1, 0)}
dir = [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]

def is_valid(x, y):
    return 0 <= x < n and 0 <= y < m and ar[x][y] != '#' and not visited[x][y]

def bfs(sx, sy):
    q = deque()
    q.append((sx, sy))
    visited[sx][sy] = True

    while q:
        x, y = q.popleft()
        if ar[x][y] == 'B':
            while (x, y) != (sx, sy):
                d = br[x][y]
                path.append(d)
                dx, dy = reverse[d]
                x += dx
                y += dy
            return True

        for dx, dy, d in dir:
            nx, ny = x + dx, y + dy
            if is_valid(nx, ny):
                visited[nx][ny] = True
                br[nx][ny] = d
                q.append((nx, ny))
    return False

found = False
for i in range(n):
    for j in range(m):
        if ar[i][j] == 'A':
            found = True
            if bfs(i, j):
                print("YES")
                print(len(path))
                print(''.join(reversed(path)))
            else:
                print("NO")
            break
    if found:
        break
