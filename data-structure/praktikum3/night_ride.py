import heapq

def dijkstra(adj:dict, start):
    heap = [(0, start)]
    distances = {node: float('inf') for node in adj}
    distances[start] = 0
    while heap:
        curr_dist, curr_node = heapq.heappop(heap)
        if curr_dist > distances[curr_node]:
            continue
        for connection in adj[curr_node]:
            neighbor, weight = list(connection.items())[0]
            distance = curr_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))
    return distances

def new_graph(number_of_nodes = 1, nodes_name = None):
    adj = dict()
    if(nodes_name != None):
        for node in nodes_name:
            adj[node] = list()
    else:
        for i in range(1,number_of_nodes+1):
            adj[i] = list()
    return adj

def add_connection(adj, u, v, w, directed = False):
    if(not directed):
        adj[u].append({v: w})
        adj[v].append({u: w})
    else:
        adj[u].append({v: w})

n, m, s, f = map(int, input().split())
nodes = [i for i in range(1, n + 1)]
adj = new_graph(n, nodes)
for _ in range(m):
    u, v, w = map(int, input().split())
    add_connection(adj, u, v, w)

distance = dijkstra(adj, s)
print(distance)

# 7 7 1 7
# 1 2 1
# 2 3 2
# 3 4 2
# 3 5 3
# 3 6 5
# 6 7 1
# 7 5 2