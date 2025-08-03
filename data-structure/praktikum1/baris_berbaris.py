n = int(input())
# 7
the_list = []
result = []

for i in range(1, n+1):
    the_list.append(i)

for i in range(0, n*2, 2):
    the_list.append(the_list[i])

for i in range(1, n*2, 2):
    result.append(the_list[i])

print(*result)