import heapq

def djikstra(graph, start, n):
    distance = [float('inf')] * n
    distance[start] = 0
    previous = [None] * n
    heap = [(0, start)]

    while heap:
        cost, node = heapq.heappop(heap)

        for neighbor in graph[node]:
            to, weight = neighbor
            if cost + weight < distance[to]:
                distance[to] = cost + weight
                previous[to] = node
                heapq.heappush(heap, (distance[to], to))

    return distance, previous

def build_path(preveous, end):
    path = []
    while end is not None:
        path.append(end)
        end = preveous[end]
    return path[::-1]

n = 9
edge = [(0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7), (2, 5, 4), (2, 8, 2), (3, 4, 9), (3, 5, 14), (4, 5, 10), (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7)]

graph = [[] for _ in range(n)]

for x, y, z in edge:
    graph[x].append((y,z))
    graph[y].append((x,z))

distance, previous = djikstra(graph, 0, n)
path = [build_path(previous, i) for i in range(n)]
for i in range(n):
    print(f'shortest path to node {i}: {path[i]}, total: {distance[i]}')