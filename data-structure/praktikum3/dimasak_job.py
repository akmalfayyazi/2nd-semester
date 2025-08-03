from functools import cmp_to_key

def comparator(a,b):
    return a[2] - b[2]

def kruskals_mst(V, edges):
    
    edges = sorted(edges,key=cmp_to_key(comparator))
    
    merge = 0

    dsu = DSU(V)
    cost = 0
    count = 0
    for x, y, w in edges:
        
        if dsu.find_parent(x) != dsu.find_parent(y):
            dsu.union(x, y)
            cost += w
            count += 1
            if count == V - 1:
                break
        else:
            count += 1
    return max(dsu.rank)-1, merge, cost

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n

    def find_parent(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find_parent(self.parent[i])
        return self.parent[i]

    def union(self, x, y):
        s1 = self.find_parent(x)
        s2 = self.find_parent(y)
        if s1 != s2:
            if self.rank[s1] < self.rank[s2]:
                self.parent[s1] = s2
            elif self.rank[s1] > self.rank[s2]:
                self.parent[s2] = s1
            else:
                self.parent[s2] = s1
                self.rank[s1] += 1
                
n, e = map(int, input().split())
edge = []
for _ in range(e):
    u, v, w = map(int, input().split())
    edge.append((u, v, w))


result = kruskals_mst(n, edge)
print(*result)

# 3 3
# 0 1 10
# 1 2 5
# 0 2 3