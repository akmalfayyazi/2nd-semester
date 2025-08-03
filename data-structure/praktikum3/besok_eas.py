class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.edges = []

    def add_edge(self, u, v, w):
        self.edges.append((w, u, v))  

def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]

def union(parent, rank, x, y):
    if rank[x] < rank[y]:
        parent[x] = y
    elif rank[x] > rank[y]:
        parent[y] = x
    else:
        parent[y] = x
        rank[x] += 1

def algo_mst(graph):
    parent = [i for i in range(graph.V + 1)]  
    rank = [0] * (graph.V + 1)
    graph.edges.sort()

    mst = []
    total_cost = 0

    for w, u, v in graph.edges:
        x = find(parent, u)
        y = find(parent, v)
        if x != y:
            mst.append((u, v, w))
            total_cost += w
            union(parent, rank, x, y)
        if len(mst) == graph.V - 1:
            break

    return total_cost

n, m = map(int, input().split())
graph = Graph(n)
for _ in range(m):
    u, v, w = map(int, input().split())
    graph.add_edge(u, v, w)

total = algo_mst(graph)
print(total)

# 5 6
# 1 2 1
# 2 3 2
# 1 3 3
# 3 4 4
# 1 5 1
# 4 5 3