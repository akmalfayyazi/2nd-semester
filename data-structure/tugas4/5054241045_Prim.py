n = 9
visited = set()
distance = {i: float('inf') for i in range(n)}
distance[0] = 0
parent = [-1] * n

edge = [(0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7), (2, 5, 4), (2, 8, 2), (3, 4, 9), (3, 5, 14), (4, 5, 10), (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7)]
graph = [[] for _ in range(n)]
for x, y, z in edge:
    graph[x].append((y, z))
    graph[y].append((x, z))

while len(visited) != n:
    u = -1
    min_dist = float('inf')
    for i in range(n):
        if i not in visited and distance[i] < min_dist:
            min_dist = distance[i]
            u = i
    visited.add(u)
    for v, w in graph[u]:
        if v not in visited and w < distance[v]:
            distance[v] = w
            parent[v] = u

for i in range(1, n):
    print(f'{parent[i]} - {i}')
print(f'MST: {sum(distance.values())}')