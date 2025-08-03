node = 7
edge = [(0,1), (0,2), (1,2), (1,3), (2,4), (3, 4), (4,5), (5,6)]

adj_matrix = [[0] * node  for _ in range(node)]

for u, v in edge:
    adj_matrix[u][v] = 1
    adj_matrix[v][u] = 1

print(adj_matrix)