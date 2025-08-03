from collections import deque

def bfs(graph, start, end):
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        node, path = queue.popleft()

        if node == end:
            return path
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

n = 7
edge = [(0,1), (0,2), (1,2), (1,3), (2,4), (3, 4), (4,5), (5,6)]

graph = [[] for _ in range(n)]
for x, y in edge:
    graph[x].append(y)
    graph[y].append(x)

for i in range(n):
    graph[i].sort()

print(bfs(graph, 0, 6))