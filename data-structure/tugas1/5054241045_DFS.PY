def dfs(graph, start, end, path: list, visited: set):
    visited.add(start)
    if start == end:
        return path

    for neighbor in graph[start]:
        if neighbor not in visited:
            path.append(neighbor)
            result = dfs(graph, neighbor, end, path, visited)
            if result:
                return result

n = 7
edge = [(0,1), (0,2), (1,2), (1,3), (2,4), (3, 4), (4,5), (5,6)]

graph = [[] for _ in range(n)]

for x, y in edge:
    graph[x].append(y)
    graph[y].append(x)
visited = set()

print(graph)