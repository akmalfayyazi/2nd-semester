nodes = 9
edge = [(0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7), (2, 5, 4), (2, 8, 2), (3, 4, 9), (3, 5, 14), (4, 5, 10), (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7)]
sorted_edges = sorted(edge, key=lambda x: x[-1])
parent = [i for i in range(nodes)]
edge_visit = set()

def count_mst(mst_edge):
    count = 0
    for _, _, weight in mst_edge:
        count += weight
    return count

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(x, y):
    rootx = find(x)
    rooty = find(y)
    if rootx != rooty:
        parent[rooty] = rootx
        return False
    return True

while len(edge_visit) != nodes-1:
    for x, y, weight in sorted_edges:
        if not union(x, y):
            edge_visit.add((x, y, weight))

result = sorted(edge_visit, key=lambda x: x[-1])
print(f'{result}\nMST: {count_mst(edge_visit)}')