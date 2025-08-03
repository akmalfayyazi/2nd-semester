import heapq

def minimum_money(city):
    n = len(city)
    visited = [False] * n
    min_dist = [float('inf')] * n
    min_dist[0] = 0
    heap = [(0, 0)]
    total_cost = 0

    while heap:
        cost, u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        total_cost += cost

        for v in range(n):
            if not visited[v]:
                distance = min(abs(city[u][0] - city[v][0]), abs(city[u][1] - city[v][1]))
                if distance < min_dist[v]:
                    min_dist[v] = distance
                    heapq.heappush(heap, (distance, v))

    return total_cost

t = int(input())
for _ in range(t):
    n = int(input())
    x = list(map(int, input().split()))
    y = list(map(int, input().split()))
    points = [[x[i], y[i]] for i in range(n)]
    print(minimum_money(points))