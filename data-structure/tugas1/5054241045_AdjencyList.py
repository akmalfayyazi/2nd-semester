node = 7
edge = [(0,1), (0,2), (1,2), (1,3), (2,4), (3, 4), (4,5), (5,6)]

adjency_list = [[] for _ in range(node)]

for x, y in edge:
    adjency_list[x].append(y)
    adjency_list[y].append(x)

print(adjency_list)